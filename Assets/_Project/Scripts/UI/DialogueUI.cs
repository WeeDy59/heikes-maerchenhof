using System;
using System.Collections.Generic;
using TMPro;
using UnityEngine;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Gespräche mit großen Porträts. Tippen zeigt erst den ganzen Satz, dann den nächsten.</summary>
    public class DialogueUI : UIWindow
    {
        public static DialogueUI Instance { get; private set; }
        protected override string Title { get { return ""; } }
        protected override Vector2 Size { get { return new Vector2(1640, 330); } }
        protected override bool HasRibbon { get { return false; } }
        protected override bool CanClose { get { return false; } }

        private TextMeshProUGUI text, speaker, heading;
        private Image left, right, plate;
        private RectTransform next;
        private List<DialogueLine> lines;
        private Action done;
        private int index;
        private float chars;
        private string shown = "";

        protected override void Awake()
        {
            Instance = this;
            DialogueSystem.Presenter = Present;
        }

        protected override void OnDestroy()
        {
            base.OnDestroy();
            if (Instance == this) { Instance = null; DialogueSystem.Presenter = null; DialogueSystem.Clear(); }
        }

        public static string Portrait(string who, string mood)
        {
            if (string.IsNullOrEmpty(mood)) mood = "froehlich";
            string key = who == "heike" ? HeikeVisualBuilder.Portrait(mood) : "portrait_" + who + "_" + mood;
            if (Art.Has(key)) return key;
            key = "portrait_" + who + "_froehlich";
            return Art.Has(key) ? key : "portrait_puenktchen_froehlich";
        }

        protected override void Build()
        {
            frame.anchorMin = frame.anchorMax = new Vector2(0.5f, 0f);
            frame.anchoredPosition = new Vector2(0, 190);
            left = Face("Links", -590);
            right = Face("Rechts", 590);
            left.transform.SetSiblingIndex(1);
            right.transform.SetSiblingIndex(2);
            plate = UIFactory.Panel(frame, "ui_ribbon", -470, 164, 560, 104, false);
            speaker = UIFactory.Text(plate.transform, "", 0, 8, 380, 64, 40, TextAlignmentOptions.Center, true);
            speaker.color = UIFactory.Cream;
            heading = UIFactory.Text(frame, "", 420, 124, 640, 36, 23, TextAlignmentOptions.Right);
            heading.color = UIFactory.InkSoft;
            text = UIFactory.Text(frame, "", 0, -26, 1480, 190, 40, TextAlignmentOptions.TopLeft);
            text.enableAutoSizing = true;
            next = UIFactory.Image("Weiter", frame, "icon_pfeil_r", 740, -108, 72, 72).rectTransform;
            var b = UIFactory.Stretch("Tippfläche", frame.parent).gameObject.AddComponent<Image>();
            b.sprite = Art.Get("ui_white");
            b.color = new Color(1f, 1f, 1f, 0.004f);
            var click = b.gameObject.AddComponent<Button>();
            click.transition = Selectable.Transition.None;
            click.onClick.AddListener(Advance);
            UIFactory.Button(frame.parent, "ui_btn_wood", "Überspringen", 0, 0, 280, 70, Skip, 27);
            var skip = (RectTransform)frame.parent.GetChild(frame.parent.childCount - 1);
            skip.anchorMin = skip.anchorMax = new Vector2(1f, 1f);
            skip.anchoredPosition = new Vector2(-170, -60);
        }

        /// <summary>Porträt, das unten hinter dem Rahmen verschwindet.</summary>
        private Image Face(string label, float x)
        {
            Image i = UIFactory.Image(label, frame.parent, "", x, 606, 520, 590);
            i.rectTransform.anchorMin = i.rectTransform.anchorMax = new Vector2(0.5f, 0f);
            i.rectTransform.anchoredPosition = new Vector2(x, 606);
            i.raycastTarget = false;
            return i;
        }

        private void Present(string title, List<DialogueLine> talk, Action finished)
        {
            lines = talk;
            done = finished;
            index = 0;
            Open();
            heading.text = title;
            if (HUDController.Instance != null) HUDController.Instance.SetVisible(false);
            Show();
        }

        private void Show()
        {
            DialogueLine l = lines[index];
            bool me = l.speaker == "heike";
            Image face = me ? left : right;
            Image other = me ? right : left;
            bool teller = l.speaker == "erzaehler" || string.IsNullOrEmpty(GameDatabase.SpeakerName(l.speaker));
            UIFactory.SetSprite(face, teller ? "" : Portrait(l.speaker, l.mood));
            face.color = Color.white;
            if (teller) other.enabled = false;
            plate.gameObject.SetActive(!teller);
            if (other.enabled) other.color = new Color(0.68f, 0.62f, 0.62f, 1f);
            if (index == 0) other.enabled = false;
            CozyTween.Pop(face.transform, 0.95f, 0.3f);
            speaker.text = GameDatabase.SpeakerName(l.speaker);
            plate.rectTransform.anchoredPosition = new Vector2(me ? -470 : 470, 164);
            heading.rectTransform.anchoredPosition = new Vector2(me ? 420 : -420, 104);
            heading.alignment = me ? TextAlignmentOptions.Right : TextAlignmentOptions.Left;
            shown = l.text;
            text.text = shown;
            text.maxVisibleCharacters = 0;
            chars = 0f;
            next.gameObject.SetActive(false);
            if (l.speaker == "puenktchen") AudioManager.Play("piep");
        }

        protected override void Update()
        {
            base.Update();
            if (!IsOpen || lines == null) return;
            if (chars < shown.Length)
            {
                int before = (int)chars;
                chars += Time.unscaledDeltaTime * 48f;
                text.maxVisibleCharacters = (int)chars;
                if ((int)chars / 4 != before / 4) AudioManager.Play("text", lines[index].speaker == "heike" ? 1.1f : 0.9f);
                if (chars >= shown.Length) { text.maxVisibleCharacters = 99999; next.gameObject.SetActive(true); }
            }
            else next.anchoredPosition = new Vector2(740 + Mathf.Sin(Time.unscaledTime * 5f) * 8f, -108);
            var k = UnityEngine.InputSystem.Keyboard.current;
            if (k != null && (k.escapeKey.wasPressedThisFrame || k.spaceKey.wasPressedThisFrame)) Advance();
        }

        private void Advance()
        {
            if (!IsOpen || lines == null) return;
            if (chars < shown.Length) { chars = shown.Length; text.maxVisibleCharacters = 99999; next.gameObject.SetActive(true); return; }
            index++;
            AudioManager.Play("seite");
            if (index < lines.Count) Show();
            else Finish();
        }

        /// <summary>Wird das Gespräch von außen geschlossen, bleibt nichts hängen; es beginnt später einfach von vorn.</summary>
        protected override void OnClosed()
        {
            if (lines == null) return;
            lines = null;
            done = null;
            if (HUDController.Instance != null) HUDController.Instance.SetVisible(true);
            DialogueSystem.Clear();
        }

        private void Skip() { if (IsOpen) Finish(); }

        private void Finish()
        {
            lines = null;
            Close();
            if (HUDController.Instance != null) HUDController.Instance.SetVisible(true);
            Action d = done;
            done = null;
            if (d != null) d();
        }
    }
}
