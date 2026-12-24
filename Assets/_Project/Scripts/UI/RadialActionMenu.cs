using System;
using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Großes Ring-Menü an einem angetippten Beet: Säen, Gießen, Düngen, Ernten, Verschieben.</summary>
    public class RadialActionMenu : MonoBehaviour
    {
        public static RadialActionMenu Instance { get; private set; }
        private class Entry { public string Icon, Text; public Action Do; }

        private RectTransform ring;
        private PlacedObject target;
        private TextMeshProUGUI info;
        public bool Visible { get { return ring != null && ring.gameObject.activeSelf; } }

        private void Awake() { Instance = this; }
        private void OnDestroy() { if (Instance == this) Instance = null; }

        public void Hide()
        {
            if (!Visible) return;
            ring.gameObject.SetActive(false);
            target = null;
            if (FarmInteractionController.Instance != null) FarmInteractionController.Instance.Select(null);
        }

        public void ShowFor(PlacedObject o)
        {
            target = o;
            if (ring == null) ring = UIFactory.Rect("Ring", transform, 0, 0, 10, 10);
            UIFactory.Clear(ring);
            ring.gameObject.SetActive(true);
            FarmInteractionController c = FarmInteractionController.Instance;
            var list = new List<Entry>();
            if (CropSystem.IsEmpty(o))
            {
                list.Add(new Entry { Icon = "item_" + c.SowCrop, Text = "Säen", Do = () => c.Do(o, FarmTool.Saeen) });
                list.Add(new Entry { Icon = "icon_saat", Text = "Auswählen", Do = () => SeedPickerUI.Instance.OpenFor(o) });
            }
            else
            {
                if (!o.watered) list.Add(new Entry { Icon = "icon_wasser", Text = "Gießen", Do = () => c.Do(o, FarmTool.Giessen) });
                list.Add(new Entry { Icon = "item_hofmist", Text = "Düngen", Do = () => SeedPickerUI.Instance.OpenFertilizer(o) });
                if (CropSystem.IsRipe(o)) list.Add(new Entry { Icon = "icon_ernte", Text = "Ernten", Do = () => c.Do(o, FarmTool.Ernten) });
            }
            list.Add(new Entry { Icon = "icon_verschieben", Text = "Verschieben", Do = () => BuildMode.Instance.StartMove(o) });
            for (int i = 0; i < list.Count; i++)
            {
                Entry e = list[i];
                float a = (90f + (i - (list.Count - 1) * 0.5f) * -52f) * Mathf.Deg2Rad;
                Button b = UIFactory.Round(ring, "cream", e.Icon, Mathf.Cos(a) * 190, Mathf.Sin(a) * 175, 132, () => { Hide(); e.Do(); });
                Image label = UIFactory.Panel(b.transform, "ui_pill", 0, -72, 176, 44, false);
                UIFactory.Text(label.transform, e.Text, 0, 2, 156, 38, 25, TextAlignmentOptions.Center, true);
                CozyTween.Pop(b.transform, 0.2f, 0.26f + i * 0.05f);
            }
            Image p = UIFactory.Panel(ring, "ui_card", 0, -110, 370, 84, false);
            info = UIFactory.Text(p.transform, "", 0, 2, 340, 72, 26);
            Tick();
            Place();
        }

        private void Tick()
        {
            if (target == null || info == null) return;
            CropData c = GameDatabase.Crop(target.crop);
            if (c == null) { info.text = "Dieses Beet ist frei."; return; }
            info.text = CropSystem.IsRipe(target) ? c.name + " ist reif!" : c.name + "\nNoch " + GameTime.Format(target.ready - GameTime.Now);
        }

        private void Place()
        {
            if (target == null || FarmCameraController.Instance == null) return;
            Vector2 s = FarmCameraController.Instance.ToScreen(FarmGridManager.WorldOf(target));
            Vector2 local;
            var parent = (RectTransform)ring.parent;
            RectTransformUtility.ScreenPointToLocalPointInRectangle(parent, s, null, out local);
            Rect r = parent.rect;
            local.x = Mathf.Clamp(local.x, r.xMin + 300, r.xMax - 300);
            local.y = Mathf.Clamp(local.y, r.yMin + 260, r.yMax - 300);
            ring.anchoredPosition = local;
        }

        private float timer;

        private void Update()
        {
            if (!Visible) return;
            Place();
            timer -= Time.unscaledDeltaTime;
            if (timer <= 0f) { timer = 0.5f; Tick(); }
        }
    }
}
