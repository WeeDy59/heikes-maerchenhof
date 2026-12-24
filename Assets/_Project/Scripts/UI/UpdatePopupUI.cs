using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Hinweis auf eine neue Version mit Änderungsliste und Download-Knopf.</summary>
    public class UpdatePopupUI : UIWindow
    {
        public static UpdatePopupUI Instance { get; private set; }
        private string version = "", notes = "", url = "";
        private TextMeshProUGUI head, log;
        private RectTransform content;
        private ScrollRect scroll;
        protected override string Title { get { return "Neuigkeiten"; } }
        protected override Vector2 Size { get { return new Vector2(1180, 780); } }

        protected override void Awake() { Instance = this; }

        protected override void Build()
        {
            head = UIFactory.Text(frame, "", 0, 230, 1040, 90, 36, TextAlignmentOptions.Center, true);
            content = UIFactory.Scroll(frame, 0, -10, 1020, 360, out scroll);
            log = UIFactory.Text(content, "", 0, 0, 980, 350, 28, TextAlignmentOptions.TopLeft);
            log.enableAutoSizing = false;
            log.overflowMode = TextOverflowModes.Overflow;
            UIFactory.Button(frame, "ui_btn_green", "Jetzt herunterladen", 210, -284, 480, 104, () => { Application.OpenURL(url); Close(); }, 36, "icon_download");
            UIFactory.Button(frame, "ui_btn_wood", "Später", -290, -284, 300, 104, Close, 36);
        }

        public void Show(string v, string changes, string link)
        {
            version = v;
            notes = changes;
            url = link;
            Open();
        }

        public override void Refresh()
        {
            head.text = "Ein neues Update für Heikes Märchenhof ist da!\nVersion " + version;
            log.text = string.IsNullOrEmpty(notes) ? "Kleine Verbesserungen und ganz viel Liebe." : notes;
            float h = Mathf.Max(350, log.GetPreferredValues(log.text, 980, 0).y + 20);
            log.rectTransform.sizeDelta = new Vector2(980, h);
            UIFactory.Top(log.rectTransform, 0, 4);
            UIFactory.SetHeight(content, h + 8);
        }
    }
}
