using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.InputSystem;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Gemeinsame Grundlage aller Fenster: Abdunklung, Holzrahmen, Schleife, Schließen-Knopf und Zurück-Taste.</summary>
    public abstract class UIWindow : MonoBehaviour
    {
        private static readonly List<UIWindow> open = new List<UIWindow>();
        private static int closedFrame = -1;

        public static bool AnyOpen { get { open.RemoveAll(w => w == null); return open.Count > 0; } }
        public bool IsOpen { get { return open.Contains(this); } }

        protected RectTransform frame;
        protected TextMeshProUGUI titleLabel;
        protected CanvasGroup group;
        private RectTransform root;
        private Image shade;
        private bool built;
        private Button moveButton;

        protected abstract string Title { get; }
        protected virtual Vector2 Size { get { return new Vector2(1500, 900); } }
        protected virtual string FrameSprite { get { return "ui_panel"; } }
        protected virtual bool CanClose { get { return true; } }
        protected virtual bool HasRibbon { get { return true; } }

        /// <summary>Gehört das Fenster zu einem Gebäude auf dem Hof, bekommt es oben links den Knopf „Verschieben“ (null = keiner).</summary>
        protected virtual PlacedObject MoveTarget { get { return null; } }

        protected virtual void Awake() { }

        private void EnsureBuilt()
        {
            if (built) return;
            built = true;
            root = UIFactory.Stretch("Fenster", transform);
            group = root.gameObject.AddComponent<CanvasGroup>();
            RectTransform s = UIFactory.Stretch("Abdunklung", root);
            s.offsetMin = new Vector2(-400, -400);
            s.offsetMax = new Vector2(400, 400);
            shade = s.gameObject.AddComponent<Image>();
            shade.sprite = Art.Get("ui_white");
            shade.color = new Color(0.16f, 0.09f, 0.08f, 0.55f);
            var bg = s.gameObject.AddComponent<Button>();
            bg.transition = Selectable.Transition.None;
            bg.onClick.AddListener(() => { if (CanClose) Close(); });
            Image f = UIFactory.Panel(root, FrameSprite, 0, HasRibbon ? -24 : 0, Size.x, Size.y);
            frame = f.rectTransform;
            if (HasRibbon)
            {
                Image r = UIFactory.Panel(frame, "ui_ribbon", 0, Size.y * 0.5f - 12, Mathf.Min(Size.x * 0.72f, 860), 130, false);
                titleLabel = UIFactory.Text(r.transform, Title, 0, 10, r.rectTransform.sizeDelta.x - 250, 84, 50, TextAlignmentOptions.Center, true);
                titleLabel.color = UIFactory.Cream;
            }
            Build();
            if (CanClose) UIFactory.Round(frame, "red", "icon_schliessen", Size.x * 0.5f - 34, Size.y * 0.5f - 34, 104, Close);
            moveButton = UIFactory.Button(frame, "ui_btn_wood", "Verschieben", -Size.x * 0.5f + 134, Size.y * 0.5f - 22, 300, 84, MoveBuilding, 30, "icon_verschieben");
            root.gameObject.SetActive(false);
        }

        private void MoveBuilding()
        {
            PlacedObject o = MoveTarget;
            Close();
            if (o != null && BuildMode.Instance != null) BuildMode.Instance.StartMove(o);
        }

        /// <summary>Feste Teile des Fensters (einmalig).</summary>
        protected abstract void Build();

        /// <summary>Inhalt auffrischen, bei jedem Öffnen und nach Änderungen.</summary>
        public virtual void Refresh() { }

        public virtual void Open()
        {
            EnsureBuilt();
            if (RadialActionMenu.Instance != null) RadialActionMenu.Instance.Hide();
            root.gameObject.SetActive(true);
            transform.SetAsLastSibling();
            if (!open.Contains(this)) open.Add(this);
            AudioManager.Ducked = true;
            AudioManager.Play("auf");
            Refresh();
            moveButton.gameObject.SetActive(MoveTarget != null);
            group.alpha = 0f;
            CozyTween.Fade(group, 1f, 0.16f);
            CozyTween.Pop(frame, 0.86f, 0.3f);
        }

        public virtual void Close()
        {
            if (!open.Remove(this)) return;
            closedFrame = Time.frameCount;
            AudioManager.Ducked = AnyOpen;
            AudioManager.Play("zu");
            CozyTween.Fade(group, 0f, 0.12f, () => { if (root != null && !IsOpen) root.gameObject.SetActive(false); });
            OnClosed();
        }

        protected virtual void OnClosed() { }

        protected virtual void OnDestroy() { open.Remove(this); }

        private float timer;

        protected virtual void Update()
        {
            if (!IsOpen) return;
            timer -= Time.unscaledDeltaTime;
            if (timer <= 0f) { timer = 0.5f; SlowTick(); }
            if (open[open.Count - 1] != this || closedFrame == Time.frameCount) return;
            Keyboard k = Keyboard.current;
            if (k != null && k.escapeKey.wasPressedThisFrame && CanClose) Close();
        }

        /// <summary>Zweimal pro Sekunde, solange das Fenster offen ist (für laufende Uhren).</summary>
        protected virtual void SlowTick() { }

        public static void CloseAll()
        {
            foreach (UIWindow w in open.ToArray()) if (w != null) w.Close();
        }

        public static bool ClosedThisFrame { get { return closedFrame == Time.frameCount; } }
    }
}
