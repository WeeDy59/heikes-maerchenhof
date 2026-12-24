using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Level-Aufstieg mit Blütenregen, Geschenk und Übersicht der Neuheiten.</summary>
    public class LevelUpPopup : UIWindow
    {
        private readonly Queue<int> queue = new Queue<int>();
        private int level;
        private RectTransform body;
        protected override string Title { get { return "Neues Level!"; } }
        protected override Vector2 Size { get { return new Vector2(1240, 780); } }

        private void OnEnable() { EventBus.LevelUp += Add; }
        private void OnDisable() { EventBus.LevelUp -= Add; }
        private void Add(int l) { queue.Enqueue(l); }
        protected override void Build() { body = UIFactory.Rect("Inhalt", frame, 0, 0, 10, 10); }

        protected override void Update()
        {
            base.Update();
            if (IsOpen || queue.Count == 0 || AnyOpen || DialogueSystem.Busy) return;
            if (BuildMode.Instance != null && BuildMode.Instance.Active) return;
            // Mehrere Aufstiege auf einmal zusammenfassen
            while (queue.Count > 0) level = queue.Dequeue();
            Open();
            AudioManager.Play("level");
            Haptics.Light();
            if (ParticleEffectsManager.Instance != null) ParticleEffectsManager.Instance.PetalRain(70);
        }

        public override void Refresh()
        {
            UIFactory.Clear(body);
            LevelData info = LevelSystem.Info(level);
            Image star = UIFactory.Image("Stern", body, "icon_ep", -410, 130, 300, 300);
            CozyTween.Pop(star.transform, 0.2f, 0.7f);
            UIFactory.Text(star.transform, level.ToString(), 0, 0, 170, 130, 90, TextAlignmentOptions.Center, true);
            UIFactory.Text(body, LevelSystem.Title, -410, -50, 380, 90, 32, TextAlignmentOptions.Center, true);
            UIFactory.Price(body, info.taler, 0, -470, -130, 34);
            if (info.stars > 0) UIFactory.Price(body, 0, info.stars, -290, -130, 34);
            List<KeyValuePair<string, string>> news = LevelSystem.Unlocks(level);
            UIFactory.Text(body, news.Count > 0 ? "Das ist neu:" : "Dein Hof wächst und gedeiht!", 180, 240, 760, 56, 36, TextAlignmentOptions.Center, true);
            for (int i = 0; i < news.Count && i < 8; i++)
            {
                Image c = UIFactory.Panel(body, "ui_card", -105 + i % 4 * 190, 110 - i / 4 * 194, 182, 184, false);
                UIFactory.Image("Bild", c.transform, news[i].Key, 0, 22, 120, 104);
                UIFactory.Text(c.transform, news[i].Value, 0, -62, 166, 48, 20);
            }
            if (news.Count == 0) UIFactory.Image("Heike", body, HeikeVisualBuilder.Portrait("stolz"), 180, 10, 330, 370);
            UIFactory.Button(body, "ui_btn_green", "Juhu!", 0, -290, 340, 104, Close, 44);
        }
    }
}
