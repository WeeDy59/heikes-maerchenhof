using System;
using TMPro;
using UnityEngine;
using UnityEngine.EventSystems;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Text, der die Einstellung „Große Schrift“ beachtet.</summary>
    public class CozyText : MonoBehaviour
    {
        public float BaseSize = 34f;
        private TextMeshProUGUI label;

        private void Awake() { label = GetComponent<TextMeshProUGUI>(); }
        private void OnEnable() { EventBus.SettingsChanged += Apply; Apply(); }
        private void OnDisable() { EventBus.SettingsChanged -= Apply; }

        public void Apply()
        {
            if (label == null) label = GetComponent<TextMeshProUGUI>();
            if (label == null) return;
            float k = GameManager.Ready && GameManager.Save.settings.bigFont ? 1.22f : 1f;
            label.fontSizeMax = BaseSize * k;
            label.fontSize = BaseSize * k;
        }
    }

    /// <summary>Federnder Knopfdruck mit Ton.</summary>
    public class CozyButton : MonoBehaviour, IPointerDownHandler, IPointerUpHandler
    {
        public string Sound = "tipp";

        public void OnPointerDown(PointerEventData e)
        {
            var b = GetComponent<Button>();
            if (b != null && !b.interactable) return;
            CozyTween.Run(transform, "scale", 0.09f, Ease.OutQuad, t => transform.localScale = Vector3.one * (1f - 0.07f * t));
            AudioManager.Play(Sound);
            Haptics.Light();
        }

        public void OnPointerUp(PointerEventData e) { CozyTween.Pop(transform, 0.93f, 0.28f); }
    }

    /// <summary>Baukasten der Oberfläche: Holzrahmen, Pergament, runde Knöpfe, Listen und Regler.</summary>
    public static class UIFactory
    {
        public static readonly Color Ink = new Color(0.33f, 0.19f, 0.12f);
        public static readonly Color InkSoft = new Color(0.50f, 0.34f, 0.22f);
        public static readonly Color Cream = new Color(1f, 0.97f, 0.88f);
        public static readonly Color Good = new Color(0.27f, 0.48f, 0.16f);
        public static readonly Color Bad = new Color(0.72f, 0.18f, 0.16f);

        public static RectTransform Rect(string name, Transform parent, float x, float y, float w, float h)
        {
            var go = new GameObject(name, typeof(RectTransform));
            var r = (RectTransform)go.transform;
            r.SetParent(parent, false);
            r.anchorMin = r.anchorMax = r.pivot = new Vector2(0.5f, 0.5f);
            r.anchoredPosition = new Vector2(x, y);
            r.sizeDelta = new Vector2(w, h);
            return r;
        }

        /// <summary>Verankert ein Element an einer Ecke oder Kante (0/0.5/1).</summary>
        public static RectTransform Anchor(RectTransform r, float ax, float ay)
        {
            Vector2 p = r.anchoredPosition;
            r.anchorMin = r.anchorMax = new Vector2(ax, ay);
            r.anchoredPosition = p;
            return r;
        }

        public static RectTransform Stretch(string name, Transform parent)
        {
            RectTransform r = Rect(name, parent, 0, 0, 0, 0);
            r.anchorMin = Vector2.zero;
            r.anchorMax = Vector2.one;
            r.offsetMin = r.offsetMax = Vector2.zero;
            return r;
        }

        public static Image Image(string name, Transform parent, string sprite, float x, float y, float w, float h, bool sliced = false)
        {
            RectTransform r = Rect(name, parent, x, y, w, h);
            var i = r.gameObject.AddComponent<Image>();
            i.sprite = Art.Get(sprite);
            i.raycastTarget = false;
            if (sliced) i.type = UnityEngine.UI.Image.Type.Sliced;
            else i.preserveAspect = true;
            i.enabled = i.sprite != null;
            return i;
        }

        public static void SetSprite(Image i, string key)
        {
            i.sprite = Art.Get(key);
            i.enabled = i.sprite != null;
        }

        public static Image Panel(Transform parent, string sprite, float x, float y, float w, float h, bool blocks = true)
        {
            Image i = Image(sprite, parent, sprite, x, y, w, h, true);
            i.raycastTarget = blocks;
            return i;
        }

        public static TextMeshProUGUI Text(Transform parent, string text, float x, float y, float w, float h, float size = 34f, TextAlignmentOptions align = TextAlignmentOptions.Center, bool headline = false)
        {
            RectTransform r = Rect("Text", parent, x, y, w, h);
            var t = r.gameObject.AddComponent<TextMeshProUGUI>();
            t.font = headline ? Art.Headline : Art.Body;
            t.text = text;
            t.color = Ink;
            t.alignment = align;
            t.raycastTarget = false;
            t.enableAutoSizing = true;
            t.fontSizeMin = 14f;
            t.fontSizeMax = size;
            t.textWrappingMode = TextWrappingModes.Normal;
            t.overflowMode = TextOverflowModes.Truncate;
            var c = r.gameObject.AddComponent<CozyText>();
            c.BaseSize = size;
            c.Apply();
            return t;
        }

        public static Button Button(Transform parent, string sprite, string text, float x, float y, float w, float h, Action click, float size = 34f, string icon = "")
        {
            Image i = Panel(parent, sprite, x, y, w, h);
            if (i.sprite != null && i.sprite.border.sqrMagnitude > 0f) i.pixelsPerUnitMultiplier = Mathf.Clamp(136f / h, 0.9f, 2.2f);
            i.gameObject.name = "Knopf " + text;
            var b = i.gameObject.AddComponent<Button>();
            b.targetGraphic = i;
            b.transition = Selectable.Transition.ColorTint;
            ColorBlock colors = b.colors;
            colors.disabledColor = new Color(0.78f, 0.76f, 0.72f, 0.85f);
            b.colors = colors;
            i.gameObject.AddComponent<CozyButton>();
            if (click != null) b.onClick.AddListener(() => click());
            float iw = icon.Length > 0 ? h * 0.62f : 0f;
            if (icon.Length > 0) Image("Symbol", i.transform, icon, text.Length > 0 ? -w * 0.5f + iw * 0.5f + h * 0.22f : 0f, h * 0.03f, iw, iw);
            if (text.Length > 0)
            {
                float pad = h * 0.42f;
                TextMeshProUGUI t = Text(i.transform, text, iw * 0.45f, h * 0.035f, w - iw - pad, h * 0.74f, size, TextAlignmentOptions.Center, true);
                t.color = sprite == "btn_gold" || sprite == "ui_btn_gold" || sprite == "ui_btn_grey" ? Ink : Cream;
                t.textWrappingMode = TextWrappingModes.NoWrap;
            }
            return b;
        }

        public static TextMeshProUGUI Label(Button b) { return b.GetComponentInChildren<TextMeshProUGUI>(true); }

        public static Button Round(Transform parent, string color, string icon, float x, float y, float size, Action click)
        {
            Image i = Image("Rund " + icon, parent, "ui_round_" + color, x, y, size, size);
            i.raycastTarget = true;
            var b = i.gameObject.AddComponent<Button>();
            b.targetGraphic = i;
            i.gameObject.AddComponent<CozyButton>();
            if (click != null) b.onClick.AddListener(() => click());
            Image("Symbol", i.transform, icon, 0f, size * 0.02f, size * 0.6f, size * 0.6f);
            return b;
        }

        /// <summary>Senkrechte Rollliste. Inhalt hängt oben links; Höhe über SetHeight einstellen.</summary>
        public static RectTransform Scroll(Transform parent, float x, float y, float w, float h, out ScrollRect scroll)
        {
            RectTransform view = Rect("Liste", parent, x, y, w, h);
            var hit = view.gameObject.AddComponent<Image>();
            hit.sprite = Art.Get("ui_white");
            hit.color = new Color(1f, 1f, 1f, 0.004f);
            view.gameObject.AddComponent<RectMask2D>();
            scroll = view.gameObject.AddComponent<ScrollRect>();
            RectTransform content = Rect("Inhalt", view, 0, 0, w, h);
            content.anchorMin = content.anchorMax = new Vector2(0.5f, 1f);
            content.pivot = new Vector2(0.5f, 1f);
            content.anchoredPosition = Vector2.zero;
            scroll.viewport = view;
            scroll.content = content;
            scroll.horizontal = false;
            scroll.vertical = true;
            scroll.scrollSensitivity = 40f;
            scroll.decelerationRate = 0.12f;
            return content;
        }

        public static void SetHeight(RectTransform content, float height) { content.sizeDelta = new Vector2(content.sizeDelta.x, height); }

        /// <summary>Element im Inhalt einer Rollliste von oben positionieren.</summary>
        public static RectTransform Top(RectTransform r, float x, float fromTop)
        {
            r.anchorMin = r.anchorMax = new Vector2(0.5f, 1f);
            r.pivot = new Vector2(0.5f, 1f);
            r.anchoredPosition = new Vector2(x, -fromTop);
            return r;
        }

        public static void Clear(Transform t)
        {
            for (int i = t.childCount - 1; i >= 0; i--)
            {
                GameObject g = t.GetChild(i).gameObject;
                g.SetActive(false);
                UnityEngine.Object.Destroy(g);
            }
        }

        public class Bar
        {
            public RectTransform Root, Fill;
            public TextMeshProUGUI Label;
            private float width;
            public Bar(RectTransform root, RectTransform fill, TextMeshProUGUI label, float w) { Root = root; Fill = fill; Label = label; width = w; }

            public void Set(float t, string text = null)
            {
                t = Mathf.Clamp01(t);
                Fill.gameObject.SetActive(t > 0.005f);
                Fill.sizeDelta = new Vector2(Mathf.Max(Root.sizeDelta.y * 0.9f, width * t), Fill.sizeDelta.y);
                if (Label != null && text != null) Label.text = text;
            }
        }

        public static Bar Progress(Transform parent, float x, float y, float w, float h, string fill = "ui_bar_fill", float fontSize = 24f)
        {
            Image bg = Panel(parent, "ui_bar_bg", x, y, w, h, false);
            bg.pixelsPerUnitMultiplier = Mathf.Max(1f, 48f / h);
            Image f = Panel(bg.transform, fill, 0, 0, w, h, false);
            f.pixelsPerUnitMultiplier = Mathf.Max(1f, 48f / h);
            f.rectTransform.anchorMin = f.rectTransform.anchorMax = f.rectTransform.pivot = new Vector2(0f, 0.5f);
            f.rectTransform.anchoredPosition = Vector2.zero;
            TextMeshProUGUI t = Text(bg.transform, "", 0, 1, w - 20, h, fontSize);
            t.color = Cream;
            t.outlineWidth = 0.28f;
            t.outlineColor = new Color32(70, 40, 25, 255);
            return new Bar(bg.rectTransform, f.rectTransform, t, w);
        }

        public static Slider Slider(Transform parent, float x, float y, float w, float value, Action<float> changed)
        {
            Image bg = Panel(parent, "ui_bar_bg", x, y, w, 34);
            var s = bg.gameObject.AddComponent<Slider>();
            RectTransform fillArea = Stretch("Füllbereich", bg.transform);
            Image fill = Panel(fillArea, "ui_bar_fill_gold", 0, 0, 0, 0, false);
            fill.rectTransform.anchorMin = Vector2.zero;
            fill.rectTransform.anchorMax = Vector2.one;
            fill.rectTransform.offsetMin = fill.rectTransform.offsetMax = Vector2.zero;
            RectTransform handleArea = Stretch("Griffbereich", bg.transform);
            handleArea.offsetMin = new Vector2(24, 0);
            handleArea.offsetMax = new Vector2(-24, 0);
            Image knob = Image("Griff", handleArea, "ui_knob", 0, 0, 70, 70);
            knob.raycastTarget = true;
            s.fillRect = fill.rectTransform;
            s.handleRect = knob.rectTransform;
            knob.rectTransform.sizeDelta = new Vector2(70, 36);
            s.targetGraphic = knob;
            s.minValue = 0f;
            s.maxValue = 1f;
            s.value = value;
            s.onValueChanged.AddListener(v => changed(v));
            return s;
        }

        public static Button Switch(Transform parent, float x, float y, bool on, Action<bool> changed)
        {
            bool state = on;
            Button b = null;
            b = Button(parent, on ? "ui_btn_green" : "ui_btn_grey", on ? "An" : "Aus", x, y, 150, 72, null, 32);
            b.onClick.AddListener(() =>
            {
                state = !state;
                SetSprite((Image)b.targetGraphic, state ? "ui_btn_green" : "ui_btn_grey");
                TextMeshProUGUI l = Label(b);
                l.text = state ? "An" : "Aus";
                l.color = state ? Cream : Ink;
                changed(state);
            });
            return b;
        }

        public static TMP_InputField Input(Transform parent, string placeholder, float x, float y, float w, float h, Action<string> changed, bool multiline = false)
        {
            Image bg = Panel(parent, "ui_card", x, y, w, h);
            RectTransform area = Stretch("Textbereich", bg.transform);
            area.offsetMin = new Vector2(24, 8);
            area.offsetMax = new Vector2(-24, -8);
            area.gameObject.AddComponent<RectMask2D>();
            TextMeshProUGUI ph = StretchText(area, placeholder, multiline);
            ph.color = new Color(0.5f, 0.34f, 0.22f, 0.65f);
            TextMeshProUGUI tx = StretchText(area, "", multiline);
            var f = bg.gameObject.AddComponent<TMP_InputField>();
            f.textViewport = area;
            f.textComponent = tx;
            f.placeholder = ph;
            f.fontAsset = Art.Body;
            f.lineType = multiline ? TMP_InputField.LineType.MultiLineNewline : TMP_InputField.LineType.SingleLine;
            f.targetGraphic = bg;
            if (changed != null) f.onValueChanged.AddListener(v => changed(v));
            return f;
        }

        private static TextMeshProUGUI StretchText(RectTransform area, string text, bool multiline)
        {
            RectTransform r = Stretch("Text", area);
            var t = r.gameObject.AddComponent<TextMeshProUGUI>();
            t.font = Art.Body;
            t.fontSize = multiline ? 22 : 30;
            t.text = text;
            t.color = Ink;
            t.alignment = multiline ? TextAlignmentOptions.TopLeft : TextAlignmentOptions.Left;
            t.textWrappingMode = multiline ? TextWrappingModes.Normal : TextWrappingModes.NoWrap;
            t.raycastTarget = false;
            return t;
        }

        /// <summary>Zutaten- oder Wunschkärtchen: Bild mit Menge, rot wenn etwas fehlt.</summary>
        public static void ItemChip(Transform parent, string item, int have, int need, float x, float y, float size)
        {
            Image i = Image(item, parent, Art.ItemSprite(item), x, y + size * 0.12f, size * 0.8f, size * 0.8f);
            i.raycastTarget = false;
            TextMeshProUGUI t = Text(parent, have >= 0 ? have + "/" + need : need + "x", x, y - size * 0.42f, size * 1.25f, size * 0.34f, size * 0.29f);
            t.color = have >= 0 && have < need ? Bad : have >= 0 ? Good : Ink;
        }

        public static void Price(Transform parent, int taler, int stars, float x, float y, float size)
        {
            string main = stars > 0 && taler == 0 ? "icon_stern" : "icon_taler";
            TextMeshProUGUI t = Text(parent, Number(stars > 0 && taler == 0 ? stars : taler), x + size * 0.55f, y, size * 3.2f, size * 1.2f, size, TextAlignmentOptions.Left);
            t.textWrappingMode = TextWrappingModes.NoWrap;
            Image(main, parent, main, x - size * 1.75f, y, size * 1.15f, size * 1.15f);
        }

        public static string Number(int n) { return n.ToString("#,0", new System.Globalization.NumberFormatInfo { NumberGroupSeparator = "." }); }
    }
}
