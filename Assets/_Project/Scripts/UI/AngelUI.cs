using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Angeln: auswerfen, gemütlich warten, bei „Zieh!“ tippen und den Fisch an Land kurbeln. Verlieren kann man dabei nichts.</summary>
    public class AngelUI : UIWindow
    {
        private enum Step { Bereit, Wurf, Warten, Biss, Kurbeln, Fang }

        public static AngelUI Instance { get; private set; }
        protected override string Title { get { return spot == "meer" ? "Angeln am Meer" : spot == "see" ? "Angeln am Spiegelsee" : "Angeln am Bach"; } }
        protected override Vector2 Size { get { return new Vector2(1680, 940); } }

        private const float SceneW = 1040, SceneH = 585, Scale = 0.62f;
        private static readonly Vector2 Stand = new Vector2(-246, -96);
        // Rutenspitze je Heike-Bild, gemessen ab der Bildmitte
        private static readonly Vector2[] Tips = { new Vector2(168, 27), new Vector2(168, 27), new Vector2(125, 114), new Vector2(173, 71) };

        private string spot = "bach";
        private Step step;
        private float timer, time, pull;
        private FishData fish;
        private FishingSystem.Catch result;
        private Image water, heike, floater, line, bubble;
        private RectTransform scene, book, card;
        private Button action;
        private TextMeshProUGUI hint, bait;
        private UIFactory.Bar bar;
        private string shown = "";
        private Vector2 home;

        protected override void Awake() { Instance = this; }

        /// <summary>Öffnet den Angelplatz des Gebiets oder erklärt freundlich, warum es noch nicht geht.</summary>
        public static void OpenAt(int zone)
        {
            string s = FishingSystem.SpotOf(zone);
            if (s.Length == 0) { EventBus.RaiseToast("Erst muss die Quelle wieder sprudeln, dann kommen auch die Fische zurück.", "icon_wasser"); return; }
            if (!FishingSystem.Unlocked) { EventBus.RaiseToast("Ab Level " + FishingSystem.MinLevel + " packt Heike hier ihre Angel aus.", "item_pose"); return; }
            if (Instance == null) return;
            Instance.spot = s;
            Instance.Open();
        }

        protected override void Build()
        {
            RectTransform view = UIFactory.Rect("Ufer", frame, -284, 74, SceneW, SceneH);
            view.gameObject.AddComponent<RectMask2D>();
            scene = view;
            water = UIFactory.Image("Landschaft", scene, "angelbach", 0, 0, SceneW, SceneH);
            water.raycastTarget = true;
            var tap = water.gameObject.AddComponent<Button>();
            tap.transition = Selectable.Transition.None;
            tap.onClick.AddListener(Act);
            line = UIFactory.Image("Schnur", scene, "ui_white", 0, 0, 10, 3);
            line.preserveAspect = false;
            line.color = new Color(1f, 1f, 1f, 0.85f);
            floater = UIFactory.Image("Pose", scene, "item_pose", 0, 0, 36, 60);
            UIFactory.Image("Steg", scene, "item_steg", -340, -214, 400, 290);
            heike = UIFactory.Image("Heike", scene, "", Stand.x, Stand.y, 488 * Scale, 476 * Scale);
            bubble = UIFactory.Panel(scene, "ui_pill", 0, 0, 190, 74, false);
            UIFactory.Text(bubble.transform, "Zieh!", 0, 3, 160, 56, 40, TextAlignmentOptions.Center, true);

            UIFactory.Panel(frame, "ui_card", -284, -334, 1040, 178, false);
            Image chip = UIFactory.Panel(frame, "ui_card_sel", -700, -334, 170, 146);
            UIFactory.Image("Fischbrot", chip.transform, "item_" + FishingSystem.Bait, 0, 20, 96, 84);
            bait = UIFactory.Text(chip.transform, "", 0, -48, 150, 36, 28);
            var buy = chip.gameObject.AddComponent<Button>();
            buy.targetGraphic = chip;
            chip.gameObject.AddComponent<CozyButton>();
            buy.onClick.AddListener(AskBait);
            hint = UIFactory.Text(frame, "", -360, -334, 470, 140, 29, TextAlignmentOptions.Left);
            bar = UIFactory.Progress(frame, -360, -380, 460, 34, "ui_bar_fill_gold", 20);
            action = UIFactory.Button(frame, "ui_btn_green", "Auswerfen", 60, -334, 320, 122, Act, 42);
            book = UIFactory.Rect("Fischbuch", frame, 536, -34, 10, 10);
            card = UIFactory.Rect("Fang", scene, 0, 0, 10, 10);
        }

        public override void Open()
        {
            base.Open();
            if (titleLabel != null) titleLabel.text = Title;
            if (FishingSystem.Welcome()) { Refresh(); EventBus.RaiseToast("Pünktchen hat dir eine Schale Fischbrot hingestellt. Petri Heil!", "item_" + FishingSystem.Bait); }
        }

        protected override void OnClosed() { UIFactory.Clear(card); To(Step.Bereit); }

        public override void Refresh()
        {
            UIFactory.SetSprite(water, spot == "meer" ? "angelmeer" : spot == "see" ? "angelsee" : "angelbach");
            home = spot != "bach" ? new Vector2(150, -40) : new Vector2(150, -52);
            shown = "";
            if (step != Step.Fang) To(Step.Bereit);
            Book();
        }

        private void AskBait()
        {
            ConfirmPopup.Ask("Fischbrot kaufen?", "Eine Schale mit " + FishingSystem.BaitPack + " Stück. In der Windmühle kannst du Fischbrot auch selbst backen.", "item_" + FishingSystem.Bait, "Kaufen",
                () => { if (FishingSystem.BuyBait()) AudioManager.Play("taler"); To(step); }, FishingSystem.BaitCost, GameManager.CanPay(FishingSystem.BaitCost) ? "" : "Dafür fehlen noch ein paar Hof-Taler.");
        }

        // ------------------------------------------------------------------ Ablauf

        /// <summary>Der eine Knopf für alles (und jeder Tipp aufs Wasser).</summary>
        private void Act()
        {
            switch (step)
            {
                case Step.Bereit:
                    if (FishingSystem.BaitCount <= 0) { AskBait(); return; }
                    AudioManager.Play("kurbel");
                    To(Step.Wurf);
                    break;
                case Step.Warten:
                    hint.text = "Pssst! Noch ein bisschen Geduld ...";
                    break;
                case Step.Biss:
                    Haptics.Light();
                    AudioManager.Play("platsch");
                    pull = 1f;
                    if (pull >= fish.pulls) Catch(); else To(Step.Kurbeln);
                    break;
                case Step.Kurbeln:
                    Haptics.Light();
                    AudioManager.Play("kurbel");
                    pull += 1f;
                    timer = 0.25f;
                    if (pull >= fish.pulls) Catch(); else To(Step.Kurbeln);
                    break;
                case Step.Fang:
                    UIFactory.Clear(card);
                    To(Step.Bereit);
                    break;
            }
        }

        private void Catch()
        {
            result = FishingSystem.Land(fish);
            AudioManager.Play(result.New || result.Fish.id == "theodor" ? "quest" : "plopp");
            To(Step.Fang);
            ShowCatch();
            Book();
        }

        private void To(Step s)
        {
            if (hint == null) return;
            step = s;
            switch (s)
            {
                case Step.Bereit:
                    hint.text = FishingSystem.BaitCount > 0 ? "Das Wasser glitzert. Magst du die Angel auswerfen?" : "Das Fischbrot ist alle. Tippe auf die Schale, dann gibt es Nachschub.";
                    break;
                case Step.Wurf: timer = 0.6f; hint.text = "Und huiii ..."; break;
                case Step.Warten: timer = Random.Range(2f, 5.5f); hint.text = "Jetzt heißt es warten und den Grillen zuhören."; break;
                case Step.Biss: timer = 3.2f; hint.text = "Da zappelt etwas! Schnell, zieh!"; break;
                case Step.Kurbeln: hint.text = "Weiter kurbeln! Gleich hast du ihn!"; break;
                case Step.Fang: hint.text = result != null && result.Letter.Length > 0 ? "An der Schnur hing noch etwas: eine Flaschenpost!" : "Was für ein schöner Fang!"; break;
            }
            bar.Root.gameObject.SetActive(s == Step.Kurbeln);
            hint.rectTransform.anchoredPosition = new Vector2(-360, s == Step.Kurbeln ? -310 : -334);
            if (s == Step.Kurbeln) bar.Set(pull / fish.pulls, "");
            bubble.gameObject.SetActive(s == Step.Biss);
            bool wait = s == Step.Wurf || s == Step.Warten;
            UIFactory.SetSprite((Image)action.targetGraphic, wait ? "ui_btn_grey" : s == Step.Biss || s == Step.Kurbeln ? "ui_btn_gold" : "ui_btn_green");
            TextMeshProUGUI l = UIFactory.Label(action);
            l.text = s == Step.Biss ? "Zieh!" : s == Step.Kurbeln ? "Kurbeln!" : s == Step.Fang ? "Weiter angeln" : wait ? "Pssst ..." : FishingSystem.BaitCount > 0 ? "Auswerfen" : "Fischbrot";
            l.color = s == Step.Bereit || s == Step.Fang ? UIFactory.Cream : UIFactory.Ink;
            bait.text = FishingSystem.BaitCount + " Stück";
            bait.color = FishingSystem.BaitCount > 0 ? UIFactory.Ink : UIFactory.Bad;
        }

        protected override void Update()
        {
            base.Update();
            if (!IsOpen) return;
            float dt = Time.unscaledDeltaTime;
            time += dt;
            timer -= dt;
            if (timer <= 0f)
            {
                if (step == Step.Wurf) { AudioManager.Play("platsch"); To(Step.Warten); }
                else if (step == Step.Warten)
                {
                    fish = FishingSystem.Pick(spot);
                    if (fish != null) { AudioManager.Play("platsch"); Haptics.Light(); To(Step.Biss); CozyTween.Pop(bubble.transform, 0.5f, 0.3f); }
                    else To(Step.Warten);
                }
                else if (step == Step.Biss) { To(Step.Warten); hint.text = "Schwupps, wieder weg. Macht nichts, der kommt gleich noch mal!"; }
            }
            Draw();
        }

        private void Draw()
        {
            int pose = step == Step.Kurbeln || step == Step.Biss ? 2 : step == Step.Fang ? 3 : Mathf.Repeat(time, 3.4f) < 0.15f ? 1 : 0;
            string key = HeikeVisualBuilder.Key("angeln_" + pose);
            if (key != shown) { shown = key; UIFactory.SetSprite(heike, key); }
            bool swims = step != Step.Bereit && step != Step.Fang;
            floater.gameObject.SetActive(swims);
            line.gameObject.SetActive(swims);
            if (!swims) return;
            Vector2 tip = Stand + Tips[pose] * Scale;
            Vector2 p = home + new Vector2(Mathf.Sin(time * 0.7f) * 6f, Mathf.Sin(time * 2.1f) * 4f);
            if (step == Step.Wurf)
            {
                float t = 1f - Mathf.Clamp01(timer / 0.6f);
                p = Vector2.Lerp(tip, home, t) + new Vector2(0f, Mathf.Sin(t * Mathf.PI) * 130f);
            }
            else if (step == Step.Biss) p += new Vector2(Mathf.Sin(time * 23f) * 5f, -14f + Mathf.Sin(time * 17f) * 12f);
            else if (step == Step.Kurbeln) p = Vector2.Lerp(home, new Vector2(-60, -150), pull / fish.pulls) + new Vector2(Mathf.Sin(time * 15f) * 9f, Mathf.Cos(time * 11f) * 5f);
            floater.rectTransform.anchoredPosition = p;
            bubble.rectTransform.anchoredPosition = p + new Vector2(0f, 84f);
            Vector2 top = p + new Vector2(0f, 26f);
            Vector2 d = top - tip;
            line.rectTransform.anchoredPosition = (top + tip) * 0.5f;
            line.rectTransform.sizeDelta = new Vector2(d.magnitude, 3f);
            line.rectTransform.localRotation = Quaternion.Euler(0f, 0f, Mathf.Atan2(d.y, d.x) * Mathf.Rad2Deg);
        }

        // ------------------------------------------------------------------ Fang und Fischbuch

        private void ShowCatch()
        {
            UIFactory.Clear(card);
            bool letter = result.Letter.Length > 0;
            Image c = UIFactory.Panel(card, "ui_card_sel", 130, 16, 640, letter ? 540 : 430);
            float top = letter ? 220 : 165;
            string head = result.Fish.id == "theodor" ? "Der alte Theodor!" : result.New ? "Neu im Fischbuch!" : result.Record ? "Neuer Rekord!" : result.Fish.name;
            UIFactory.Text(c.transform, head, 0, top, 580, 60, 42, TextAlignmentOptions.Center, true);
            Image pic = UIFactory.Image("Fisch", c.transform, "item_" + result.Fish.id, -160, top - 130, 250, 190);
            CozyTween.Pop(pic.transform, 0.4f, 0.5f);
            UIFactory.Text(c.transform, (result.New || result.Record ? result.Fish.name + "\n" : "") + result.Size + " cm lang", 140, top - 84, 290, 90, 31);
            string gain = "+" + result.Ep + " EP" + (result.Taler > 0 ? "\n+" + UIFactory.Number(result.Taler) + " Hof-Taler" : "") + (result.Stars > 0 ? "\n+" + result.Stars + " Sternentaler" : "");
            UIFactory.Text(c.transform, gain, 140, top - 184, 290, 106, 27).color = UIFactory.Good;
            string text = result.Fish.id == "theodor" ? "Er zwinkert dir zu, rückt die Mütze gerade und schwimmt gemütlich nach Hause." : result.Fish.text;
            UIFactory.Text(c.transform, text, 0, top - 282, 570, 84, 26).color = UIFactory.InkSoft;
            if (!letter) return;
            UIFactory.Image("Flasche", c.transform, "item_flaschenpost", -240, top - 400, 120, 120);
            UIFactory.Text(c.transform, "„" + result.Letter + "“", 62, top - 400, 440, 130, 25);
        }

        private void Book()
        {
            UIFactory.Clear(book);
            UIFactory.Panel(book, "ui_card", 0, 0, 540, 770, false);
            List<FishData> all = GameDatabase.Fish.fish;
            UIFactory.Text(book, "Fischbuch " + GameManager.Save.fish.Count + " von " + all.Count, 0, 354, 480, 52, 34, TextAlignmentOptions.Center, true);
            for (int i = 0; i < all.Count; i++)
            {
                FishData f = all[i];
                FishState s = FishingSystem.State(f.id);
                Image c = UIFactory.Panel(book, s != null ? "ui_card_sel" : "ui_card_dark", -195 + i % 4 * 130, 270 - i / 4 * 116, 126, 110);
                Image pic = UIFactory.Image("Fisch", c.transform, "item_" + f.id, 0, 12, 94, 66);
                if (s == null) pic.color = new Color(0.16f, 0.12f, 0.14f, 0.5f);
                UIFactory.Text(c.transform, s != null ? s.best + " cm" : f.level > GameManager.Save.level ? "Level " + f.level : "???", 0, -38, 116, 30, 21);
                var b = c.gameObject.AddComponent<Button>();
                b.targetGraphic = c;
                c.gameObject.AddComponent<CozyButton>();
                b.onClick.AddListener(() => About(f, s));
            }
        }

        private static void About(FishData f, FishState s)
        {
            string where = (f.spot == "meer" ? "Muschelbucht" : f.spot == "see" ? "Spiegelsee" : "Bach") + (f.time == "nacht" ? ", abends und nachts" : f.time == "tag" ? ", nur bei Tageslicht" : "");
            EventBus.RaiseToast(s != null ? f.name + ": " + s.count + "x gefangen, größter " + s.best + " cm. " + where + "." : "Diesen Fisch kennst du noch nicht. Tipp: " + where + ", ab Level " + f.level + ".", s != null ? "item_" + f.id : "item_pose");
        }
    }
}
