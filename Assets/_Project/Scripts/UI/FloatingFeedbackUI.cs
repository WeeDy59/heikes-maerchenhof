using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Kleine Hinweise oben in der Mitte und Ernte-Symbole, die in den Geldbeutel oder die Scheune fliegen.</summary>
    public class FloatingFeedbackUI : MonoBehaviour
    {
        private class Note { public string Text, Icon; }
        private readonly Queue<Note> notes = new Queue<Note>();
        private RectTransform toast, flyRoot;
        private TextMeshProUGUI toastText;
        private Image toastIcon;
        private CanvasGroup toastGroup;
        private float toastLeft;
        private ObjectPool<Image> pool;
        private int flying;

        private void OnEnable() { EventBus.Toast += Add; EventBus.Gained += Fly; }
        private void OnDisable() { EventBus.Toast -= Add; EventBus.Gained -= Fly; }

        private void Start()
        {
            flyRoot = UIFactory.Stretch("Fliegende Symbole", transform);
            toast = UIFactory.Rect("Hinweis", transform, 70, -166, 960, 116);
            toast.anchorMin = toast.anchorMax = new Vector2(0.5f, 1f);
            UIFactory.Panel(toast, "ui_pill", 0, 0, 960, 112, false);
            toastIcon = UIFactory.Image("Bild", toast, "", -420, 4, 96, 96);
            toastText = UIFactory.Text(toast, "", 50, 2, 800, 92, 30);
            toastGroup = toast.gameObject.AddComponent<CanvasGroup>();
            toastGroup.blocksRaycasts = false;
            toastGroup.alpha = 0f;
            pool = new ObjectPool<Image>(NewIcon, 12);
        }

        private Image NewIcon()
        {
            Image i = UIFactory.Image("Symbol", flyRoot, "icon_taler", 0, 0, 90, 90);
            TextMeshProUGUI t = UIFactory.Text(i.transform, "", 52, -26, 120, 50, 34, TextAlignmentOptions.Left, true);
            t.color = UIFactory.Cream;
            t.outlineWidth = 0.25f;
            t.outlineColor = new Color32(80, 45, 25, 255);
            return i;
        }

        private void Add(string text, string icon)
        {
            foreach (Note n in notes) if (n.Text == text) return;
            if (toastLeft > 0.5f && toastText != null && toastText.text == text) return;
            if (notes.Count > 4) return;
            notes.Enqueue(new Note { Text = text, Icon = icon });
        }

        private void Update()
        {
            if (toast == null) return;
            if (toastLeft > 0f)
            {
                toastLeft -= Time.unscaledDeltaTime;
                if (toastLeft <= 0f) CozyTween.Fade(toastGroup, 0f, 0.2f);
                return;
            }
            if (notes.Count == 0 || toastGroup.alpha > 0.05f || DialogueSystem.Busy) return;
            Note n = notes.Dequeue();
            toast.SetAsLastSibling();
            toastText.text = n.Text;
            UIFactory.SetSprite(toastIcon, n.Icon);
            toastLeft = Mathf.Clamp(1.6f + n.Text.Length * 0.04f, 2.2f, 6f);
            CozyTween.Fade(toastGroup, 1f, 0.15f);
            CozyTween.Pop(toast, 0.8f, 0.3f);
        }

        private void Fly(string id, int amount, Vector3 world)
        {
            if (pool == null || flying >= 14 || FarmCameraController.Instance == null) return;
            Vector2 screen = FarmCameraController.Instance.ToScreen(world + new Vector3(0f, 0.6f, 0f));
            Vector2 from;
            RectTransformUtility.ScreenPointToLocalPointInRectangle(flyRoot, screen, null, out from);
            Rect r = flyRoot.rect;
            Vector2 to = id == "taler" ? new Vector2(r.xMax - 280, r.yMax - 52) : id == "stars" ? new Vector2(r.xMax - 500, r.yMax - 52) : id == "ep" ? new Vector2(r.xMin + 90, r.yMax - 80) : new Vector2(r.xMax - 226, r.yMin + 74);
            Image i = pool.Get();
            flying++;
            UIFactory.SetSprite(i, id == "ep" ? "icon_ep" : Art.ItemSprite(id));
            i.GetComponentInChildren<TextMeshProUGUI>(true).text = "+" + UIFactory.Number(amount);
            Vector2 mid = (from + to) * 0.5f + new Vector2(0f, 160f) + Random.insideUnitCircle * 60f;
            RectTransform t = i.rectTransform;
            t.anchoredPosition = from;
            CozyTween.Run(t, "flug", 0.95f, Ease.InOutSine, k =>
            {
                float q = Mathf.Max(0f, (k - 0.2f) / 0.8f);
                Vector2 a = Vector2.Lerp(from + new Vector2(0f, 60f * Mathf.Min(1f, k * 5f)), mid, q);
                t.anchoredPosition = Vector2.Lerp(a, Vector2.Lerp(mid, to, q), q);
                t.localScale = Vector3.one * (k < 0.2f ? 0.6f + k * 3f : Mathf.Lerp(1.2f, 0.6f, q));
            }, () => { flying--; pool.Return(i); });
        }
    }
}
