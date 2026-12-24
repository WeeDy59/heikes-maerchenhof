using System;
using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Brieffenster auf Pergament, für Festbriefe und Überraschungspost.</summary>
    public class LetterUI : UIWindow
    {
        private static LetterUI instance;
        private string letter = "";
        private Action after;
        private TextMeshProUGUI label;
        protected override string Title { get { return ""; } }
        protected override bool HasRibbon { get { return false; } }
        protected override string FrameSprite { get { return "ui_letter"; } }
        protected override Vector2 Size { get { return new Vector2(1160, 780); } }
        protected override void Awake() { instance = this; }

        protected override void Build()
        {
            label = UIFactory.Text(frame, "", 0, 60, 900, 480, 40);
            UIFactory.Button(frame, "ui_btn_red", "Danke!", 0, -270, 320, 96, Close, 38, "icon_herz");
        }

        public static void Show(string text, Action done = null)
        {
            if (instance == null) { if (done != null) done(); return; }
            instance.letter = text;
            instance.after = done;
            instance.Open();
        }

        public override void Refresh() { label.text = letter; AudioManager.Play("seite"); }
        protected override void OnClosed() { Action a = after; after = null; if (a != null) a(); }
    }
}
