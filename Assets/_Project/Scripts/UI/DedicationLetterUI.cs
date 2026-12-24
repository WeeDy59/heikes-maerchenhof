using System;
using TMPro;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Der Widmungsbrief beim allerersten Start. Jederzeit im Hauptmenü wieder zu lesen.</summary>
    public class DedicationLetterUI : UIWindow
    {
        public const string Letter = "„Für die beste Mama der Welt – dein ganz eigener kleiner Märchenhof zum Abschalten, Träumen und Genießen. Viel Freude im Erdbeertal!“";
        public static DedicationLetterUI Instance { get; private set; }
        private Action after;
        private TextMeshProUGUI text;
        protected override string Title { get { return ""; } }
        protected override bool HasRibbon { get { return false; } }
        protected override bool CanClose { get { return false; } }
        protected override string FrameSprite { get { return "ui_letter"; } }
        protected override Vector2 Size { get { return new Vector2(1240, 820); } }

        protected override void Awake() { Instance = this; }

        protected override void Build()
        {
            UIFactory.Image("Herz", frame, "icon_herz", 0, 270, 110, 110);
            text = UIFactory.Text(frame, Letter, 0, 30, 940, 380, 50, TextAlignmentOptions.Center, true);
            UIFactory.Image("Erdbeere links", frame, "item_baumerdbeere", -440, -230, 130, 130);
            UIFactory.Image("Erdbeere rechts", frame, "item_walderdbeere", 440, -230, 130, 130);
            UIFactory.Button(frame, "ui_btn_red", "Ins Erdbeertal", 0, -270, 440, 110, Close, 42, "icon_herz");
        }

        public void Show(Action done) { after = done; Open(); }

        public override void Refresh()
        {
            AudioManager.Play("seite");
            text.maxVisibleCharacters = 0;
            CozyTween.Run(text, "schreiben", 4.5f, Ease.Linear, t => text.maxVisibleCharacters = Mathf.CeilToInt(Letter.Length * t), () => text.maxVisibleCharacters = 99999);
        }

        protected override void OnClosed()
        {
            GameManager.Save.letterRead = true;
            GameManager.SaveSoon();
            Action a = after;
            after = null;
            if (a != null) a();
        }
    }
}
