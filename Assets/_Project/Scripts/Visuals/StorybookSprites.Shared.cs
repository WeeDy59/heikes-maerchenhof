using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Gemeinsame Motive der gemalten Symbole.</summary>
    public static partial class StorybookSpriteGenerator
    {
        private static void RegisterCurrencies()
        {
            // Währungen
            Add("icon_taler", 160, 160, 0.6f, 0.5f, 0.5f, p => { Coin(p, Pal.C(252, 206, 84), Pal.C(214, 146, 42), false); p.DropShadow(1.5f, -3f, 3f, 0.32f); });
            Add("icon_stern", 160, 160, 0.6f, 0.5f, 0.5f, p => { p.Glow(50, 50, 50, 50, Pal.C(190, 210, 255), 0.6f); Coin(p, Pal.C(190, 206, 252), Pal.C(116, 128, 214), true); p.DropShadow(1.5f, -3f, 3f, 0.32f); });
            Add("icon_ep", 160, 160, 0.6f, 0.5f, 0.5f, p =>
            {
                p.Fill(PaintPath.Star(50, 50, 44, 22, 5), B(Pal.C(255, 226, 110), Pal.C(240, 158, 50)).Vol(0.8f).Ink(2f));
                p.Shine(38, 58, 5, 9, 30, 0.6f);
                p.DropShadow(1.5f, -3f, 3f, 0.32f);
            });
            Add("icon_charme", 160, 160, 0.6f, 0.5f, 0.5f, p => { DrawFlower(p, 50, 50, 42, 6, Pal.C(250, 150, 186), Pal.Honey, 0, 0.62f); p.DropShadow(1.5f, -3f, 3f, 0.32f); });
        }

        private static void StrawHat(StorybookPainter p, float cx, float cy, float s)
        {
            float ink = s * 0.035f;
            p.Fill(PaintPath.Ellipse(cx, cy, s, s * 0.27f), B(Pal.C(250, 218, 136), Pal.C(218, 170, 88)).Vol(0.7f).Ink(ink));
            for (int i = 1; i < 4; i++) p.Stroke(PaintPath.Ellipse(cx, cy + s * 0.01f, s * (1f - i * 0.12f), s * 0.27f * (1f - i * 0.13f)), ink * 0.5f, Pal.C(190, 140, 66), 0.6f);
            var crown = PaintPath.Smooth(cx - s * 0.56f, cy + s * 0.04f, cx - s * 0.54f, cy + s * 0.42f, cx - s * 0.3f, cy + s * 0.66f, cx, cy + s * 0.7f, cx + s * 0.3f, cy + s * 0.66f, cx + s * 0.54f, cy + s * 0.42f, cx + s * 0.56f, cy + s * 0.04f, cx, cy - s * 0.07f);
            p.Fill(crown, B(Pal.C(255, 228, 152), Pal.C(228, 180, 98)).Vol(0.8f).Ink(ink));
            p.PushClip(crown);
            for (int i = 0; i < 5; i++) p.Stroke(PaintPath.Open(cx - s * 0.6f, cy + s * (0.2f + i * 0.12f), cx, cy + s * (0.13f + i * 0.13f), cx + s * 0.6f, cy + s * (0.2f + i * 0.12f)), ink * 0.45f, Pal.C(190, 140, 66), 0.55f);
            var band = PaintPath.Smooth(cx - s * 0.6f, cy + s * 0.22f, cx, cy + s * 0.12f, cx + s * 0.6f, cy + s * 0.22f, cx + s * 0.6f, cy + s * 0.04f, cx, cy - s * 0.08f, cx - s * 0.6f, cy + s * 0.04f);
            p.Fill(band, B(Pal.Strawberry, Pal.StrawberryDark).Vol(0.5f).Ink(ink * 0.7f));
            p.PopClip();
            DrawFlower(p, cx - s * 0.36f, cy + s * 0.14f, s * 0.12f, 5, Pal.Cream, Pal.Honey, 10, 0.72f);
            DrawFlower(p, cx - s * 0.14f, cy + s * 0.08f, s * 0.10f, 5, Pal.Cream, Pal.Honey, 30, 0.72f);
            DrawStrawberry(p, cx - s * 0.55f, cy + s * 0.08f, s * 0.12f, Pal.Strawberry, Pal.Honey, 15);
        }

        private static void DrawBee(StorybookPainter p, float x, float y, float s)
        {
            p.Fill(PaintPath.Ellipse(x - s * 0.2f, y + s * 0.9f, s * 0.55f, s * 0.8f, 25), B(Pal.C(236, 246, 255)).Vol(0.2f).Ink(s * 0.1f).Fade(0.85f));
            p.Fill(PaintPath.Ellipse(x + s * 0.5f, y + s * 0.85f, s * 0.5f, s * 0.75f, -20), B(Pal.C(236, 246, 255)).Vol(0.2f).Ink(s * 0.1f).Fade(0.85f));
            var body = PaintPath.Ellipse(x, y, s * 1.2f, s * 0.85f);
            p.Fill(body, B(Pal.C(255, 206, 66), Pal.HoneyDark).Vol(0.8f).Ink(s * 0.18f));
            p.PushClip(body);
            p.Stroke(PaintPath.Open(x - s * 0.1f, y + s, x - s * 0.1f, y - s), s * 0.34f, Pal.C(92, 58, 40));
            p.Stroke(PaintPath.Open(x - s * 0.75f, y + s, x - s * 0.75f, y - s), s * 0.3f, Pal.C(92, 58, 40));
            p.PopClip();
            p.Fill(PaintPath.Ellipse(x + s * 0.72f, y + s * 0.15f, s * 0.13f, s * 0.17f), B(Pal.C(50, 30, 26)).Vol(0).NoInk());
        }

        private static void ButterflyShape(StorybookPainter p, float x, float y, float s, Color a, Color b)
        {
            float ink = Mathf.Max(0.4f, s * 0.07f);
            for (int i = 0; i < 2; i++)
            {
                float d = i == 0 ? -1 : 1;
                p.Fill(PaintPath.Smooth(x, y, x + d * s * 0.5f, y + s * 0.9f, x + d * s * 1.15f, y + s * 0.85f, x + d * s * 0.95f, y + s * 0.15f), B(Pal.Light(a, 0.1f), a).Vol(0.5f).Ink(ink));
                p.Fill(PaintPath.Smooth(x, y, x + d * s * 0.9f, y, x + d * s * 0.8f, y - s * 0.65f, x + d * s * 0.3f, y - s * 0.7f), B(a, b).Vol(0.5f).Ink(ink));
                p.Fill(PaintPath.Ellipse(x + d * s * 0.75f, y + s * 0.55f, s * 0.17f, s * 0.17f), B(Pal.Cream).Vol(0).NoInk());
                p.Fill(PaintPath.Ellipse(x + d * s * 0.58f, y - s * 0.32f, s * 0.13f, s * 0.13f), B(Pal.Cream).Vol(0).NoInk());
                p.Taper(PaintPath.Open(x, y + s * 0.4f, x + d * s * 0.12f, y + s * 0.8f, x + d * s * 0.32f, y + s * 1.0f), s * 0.07f, s * 0.04f, Pal.WoodDark);
            }
            p.Fill(PaintPath.Ellipse(x, y, s * 0.11f, s * 0.52f), B(Pal.WoodDark).Vol(0.5f).Ink(ink * 0.6f));
        }

        private static void Coin(StorybookPainter p, Color c, Color dark, bool star)
        {
            p.Fill(PaintPath.Ellipse(50, 47, 42, 42), B(dark, Pal.Dark(dark, 0.15f)).Vol(0.4f).Ink(1.8f));
            p.Fill(PaintPath.Ellipse(50, 51, 41, 41), B(Pal.Light(c, 0.12f), dark).Vol(0.7f).Ink(1.4f));
            p.Stroke(PaintPath.Ellipse(50, 51, 33, 33), 1.8f, Pal.Dark(dark, 0.2f), 0.7f);
            if (star)
            {
                p.Fill(PaintPath.Star(50, 51, 25, 12, 5), B(Pal.C(255, 250, 220), Pal.C(255, 226, 130)).Vol(0.6f).Ink(1.5f));
                Sparkle(p, 80, 80, 9, Color.white);
            }
            else DrawStrawberry(p, 50, 48, 18, Pal.C(236, 152, 48), Pal.C(255, 236, 160));
            p.Shine(28, 70, 4, 9, -45, 0.75f);
        }
    }
}
