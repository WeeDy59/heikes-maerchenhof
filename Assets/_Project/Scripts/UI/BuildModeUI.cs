using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Leiste im Bau-Modus: hinstellen, drehen, einlagern, verkaufen, abbrechen.</summary>
    public class BuildModeUI : MonoBehaviour
    {
        public static BuildModeUI Instance { get; private set; }

        private RectTransform bar;
        private TextMeshProUGUI title, hint;
        private Button ok, turn, store, sell;
        private RectTransform editBanner;

        private void Awake() { Instance = this; }
        private void OnDestroy() { if (Instance == this) Instance = null; }
        private void OnEnable() { EventBus.SettingsChanged += Banner; }
        private void OnDisable() { EventBus.SettingsChanged -= Banner; }

        private void Build()
        {
            bar = UIFactory.Rect("Bauleiste", transform, 0, 118, 1180, 200);
            bar.anchorMin = bar.anchorMax = new Vector2(0.5f, 0f);
            UIFactory.Panel(bar, "ui_panel", 0, 0, 1240, 226);
            title = UIFactory.Text(bar, "", -330, 40, 460, 54, 36, TextAlignmentOptions.Left, true);
            hint = UIFactory.Text(bar, "", -330, -24, 460, 70, 25, TextAlignmentOptions.TopLeft);
            turn = UIFactory.Round(bar, "wood", "icon_drehen", -28, 0, 124, () => BuildMode.Instance.Rotate());
            store = UIFactory.Round(bar, "wood", "icon_lager", 108, 0, 124, () => BuildMode.Instance.StoreMoving());
            sell = UIFactory.Round(bar, "wood", "icon_taler", 244, 0, 124, () => BuildMode.Instance.SellMoving());
            UIFactory.Round(bar, "red", "icon_schliessen", 380, 0, 124, () => BuildMode.Instance.Cancel());
            ok = UIFactory.Round(bar, "green", "icon_haken", 520, 0, 148, () => BuildMode.Instance.Confirm());
        }

        public void Show()
        {
            if (bar == null) Build();
            bar.gameObject.SetActive(true);
            if (HUDController.Instance != null) HUDController.Instance.SetVisible(false);
            CozyTween.Pop(bar, 0.8f, 0.3f);
            Refresh();
            Banner();
        }

        public void Hide()
        {
            if (bar != null) bar.gameObject.SetActive(false);
            if (HUDController.Instance != null) HUDController.Instance.SetVisible(true);
            Banner();
        }

        public void Refresh()
        {
            BuildMode m = BuildMode.Instance;
            if (bar == null || m == null || !m.Active) return;
            title.text = m.Def.Name;
            hint.text = m.Valid ? (m.Moving != null ? "Hier passt es gut hin!" : "Zieh es an den schönsten Platz.") : "Hier ist leider kein Platz.";
            hint.color = m.Valid ? UIFactory.Good : UIFactory.Bad;
            bool fix = m.Moving != null && (m.Moving.id == "haus" || m.Moving.id == "brunnen");
            turn.interactable = m.Def.Rotatable;
            store.interactable = m.Moving != null && !fix;
            sell.interactable = m.Moving != null && !fix;
            ok.interactable = m.Valid;
        }

        private void Banner()
        {
            bool on = FarmInteractionController.Instance != null && FarmInteractionController.Instance.Tool == FarmTool.Umbauen && !(BuildMode.Instance != null && BuildMode.Instance.Active);
            if (on && editBanner == null)
            {
                editBanner = UIFactory.Rect("Umbau-Hinweis", transform, 0, 96, 900, 110);
                editBanner.anchorMin = editBanner.anchorMax = new Vector2(0.4f, 0f);
                UIFactory.Panel(editBanner, "ui_card", 0, 0, 860, 116);
                UIFactory.Text(editBanner, "Umbauen: Tippe an, was du verschieben, drehen oder einlagern möchtest.", -90, 2, 600, 84, 27);
                UIFactory.Button(editBanner, "ui_btn_green", "Fertig", 310, 2, 190, 80, () => FarmInteractionController.Instance.SetTool(FarmTool.Hand), 32);
            }
            if (editBanner != null) editBanner.gameObject.SetActive(on);
        }
    }
}
