using System;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Brieffenster auf Pergament, für Festbriefe, Karten und die Post aus dem Tal.</summary>
    public class LetterUI : UIWindow
    {
        private static LetterUI instance;
        private string letter = "", from = "", face = "";
        private ItemStack gift;
        private Action after;
        private TextMeshProUGUI label, sender, present;
        private Image portrait, item;
        protected override string Title { get { return ""; } }
        protected override bool HasRibbon { get { return false; } }
        protected override string FrameSprite { get { return "ui_letter"; } }
        protected override Vector2 Size { get { return new Vector2(1160, 780); } }
        protected override void Awake() { instance = this; }

        protected override void Build()
        {
            sender = UIFactory.Text(frame, "", 0, 284, 860, 52, 34, TextAlignmentOptions.Center, true);
            sender.color = UIFactory.Good;
            label = UIFactory.Text(frame, "", 0, 60, 900, 480, 40);
            portrait = UIFactory.Image("Absender", frame, "", -388, -236, 176, 188);
            item = UIFactory.Image("Beigabe", frame, "", 330, -248, 100, 100);
            present = UIFactory.Text(frame, "", 426, -248, 90, 60, 36, TextAlignmentOptions.Left, true);
            UIFactory.Button(frame, "ui_btn_red", "Danke!", 0, -270, 320, 96, Close, 38, "icon_herz");
        }

        public static void Show(string text, Action done = null, string sender = "", string portrait = "", ItemStack gift = null)
        {
            if (instance == null) { if (done != null) done(); return; }
            instance.letter = text;
            instance.after = done;
            instance.from = sender;
            instance.face = portrait;
            instance.gift = gift;
            instance.Open();
        }

        public override void Refresh()
        {
            bool post = from.Length > 0;
            label.text = letter;
            label.rectTransform.anchoredPosition = new Vector2(0f, post ? 44f : 60f);
            label.rectTransform.sizeDelta = new Vector2(900f, post ? 400f : 480f);
            sender.text = post ? "Post von: " + from : "";
            portrait.enabled = face.Length > 0;
            if (face.Length > 0) UIFactory.SetSprite(portrait, DialogueUI.Portrait(face, "froehlich"));
            item.enabled = gift != null;
            if (gift != null) UIFactory.SetSprite(item, "item_" + gift.id);
            present.text = gift != null ? gift.count + "x" : "";
            AudioManager.Play("seite");
        }

        protected override void OnClosed() { Action a = after; after = null; if (a != null) a(); }
    }
}
