using System;
using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Belohnungsfenster nach Aufgaben, Kapiteln und Freundschaftsgeschichten.</summary>
    public class RewardPopup : UIWindow
    {
        private class Entry { public string Head, Text; public int Taler, Stars, Ep; }
        private readonly Queue<Entry> queue = new Queue<Entry>();
        private Entry current;
        private RectTransform body;

        protected override string Title { get { return "Geschafft!"; } }
        protected override Vector2 Size { get { return new Vector2(960, 600); } }
        protected override void Awake() { StoryManager.RewardPresenter = Show; }
        protected override void OnDestroy() { base.OnDestroy(); StoryManager.RewardPresenter = null; }
        protected override void Build() { body = UIFactory.Rect("Inhalt", frame, 0, 0, 10, 10); }

        public void Show(string head, string text, int taler, int stars, int ep) { queue.Enqueue(new Entry { Head = head, Text = text, Taler = taler, Stars = stars, Ep = ep }); }

        protected override void Update()
        {
            base.Update();
            if (IsOpen || queue.Count == 0 || AnyOpen || DialogueSystem.Busy) return;
            current = queue.Dequeue();
            Open();
            AudioManager.Play("quest");
            if (ParticleEffectsManager.Instance != null) ParticleEffectsManager.Instance.PetalRain(24);
        }

        public override void Refresh()
        {
            titleLabel.text = current.Head;
            UIFactory.Clear(body);
            UIFactory.Text(body, current.Text, 0, 120, 820, 170, 38, TextAlignmentOptions.Center, true);
            int n = (current.Taler > 0 ? 1 : 0) + (current.Stars > 0 ? 1 : 0) + (current.Ep > 0 ? 1 : 0);
            float x = -(n - 1) * 125f;
            if (current.Taler > 0) { Chip("icon_taler", current.Taler, x); x += 250; }
            if (current.Stars > 0) { Chip("icon_stern", current.Stars, x); x += 250; }
            if (current.Ep > 0) Chip("icon_ep", current.Ep, x);
            UIFactory.Button(body, "ui_btn_green", "Wie schön!", 0, -208, 360, 100, Close, 40);
        }

        private void Chip(string icon, int amount, float x)
        {
            Image i = UIFactory.Image(icon, body, icon, x, -10, 120, 120);
            CozyTween.Pop(i.transform, 0.2f, 0.5f);
            UIFactory.Text(body, UIFactory.Number(amount), x, -96, 220, 50, 38, TextAlignmentOptions.Center, true);
        }
    }
}
