using System;
using UnityEngine;

namespace HeikesMaerchenhof
{
    public static partial class StorybookSpriteGenerator
    {
        private static void Ui(string key, int w, int h, float border, Action<StorybookPainter> d)
        {
            SpriteSpec s = Add("ui_" + key, w, h, w / 100f, 0.5f, 0.5f, d);
            s.Border = new Vector4(border, border, border, border);
        }

        private static void Icon(string key, Action<StorybookPainter> d)
        {
            Add("icon_" + key, 144, 144, 0.6f, 0.5f, 0.5f, p => { d(p); p.DropShadow(1.2f, -2.6f, 2.6f, 0.3f); });
        }

        private static void Wood(StorybookPainter p, float x, float y, float w, float h, float r, Color c, float ink)
        {
            var path = PaintPath.RoundRect(x, y, w, h, r);
            p.Fill(path, B(Pal.Light(c, 0.12f), Pal.Dark(c, 0.10f)).Vol(0.7f).Ink(ink));
        }

        private static void Button(StorybookPainter p, Color c)
        {
            float h = p.LogicalHeight;
            p.Fill(PaintPath.RoundRect(2.5f, 1.5f, 95, h - 5, 17), B(Pal.Dark(c, 0.42f)).Vol(0f).Ink(1f));
            p.Fill(PaintPath.RoundRect(2.5f, 6.5f, 95, h - 9, 17), B(Pal.Light(c, 0.16f), Pal.Dark(c, 0.05f)).Vol(0.5f).Wash(0.5f).Ink(1.5f));
            p.Stroke(PaintPath.RoundRect(6f, 10f, 88, h - 16, 13.5f), 0.9f, Pal.Light(c, 0.6f), 0.6f);
            p.PushClip(PaintPath.RoundRect(5, 9, 90, h - 14, 14));
            p.Fill(PaintPath.RoundRect(8, h - 15, 84, 7, 3.5f), B(Color.white).Vol(0).Wash(0).NoInk().Fade(0.20f));
            p.PopClip();
        }

        private static void RoundButton(StorybookPainter p, Color c)
        {
            p.Fill(PaintPath.Ellipse(50, 46, 45, 44), B(Pal.Dark(c, 0.45f)).Vol(0).Ink(1.4f));
            p.Fill(PaintPath.Ellipse(50, 51, 45, 44), B(Pal.Light(c, 0.14f), Pal.Dark(c, 0.06f)).Vol(0.6f).Wash(0.6f).Ink(1.9f));
            p.Stroke(PaintPath.Ellipse(50, 51, 39, 38), 1.3f, Pal.Light(c, 0.6f), 0.65f);
            p.Shine(30, 78, 9, 3.4f, 32, 0.35f);
        }

        private static void Parchment(StorybookPainter p, PaintPath path, float ink)
        {
            p.Fill(path, B(Pal.C(255, 246, 222), Pal.C(250, 232, 196)).Vol(0.28f).Wash(0.45f).Ink(ink));
        }

        private static void RegisterInterface()
        {
            Ui("panel", 384, 384, 108, p =>
            {
                Wood(p, 2, 2, 96, 96, 13, Pal.C(178, 118, 70), 1.1f);
                for (int i = 0; i < 5; i++)
                {
                    float o = 3.6f + i * 0.95f;
                    p.Stroke(PaintPath.RoundRect(o, o, 100 - 2 * o, 100 - 2 * o, 13 - o * 0.6f), 0.35f, Pal.C(120, 74, 44), 0.30f);
                }
                p.Fill(PaintPath.RoundRect(8.4f, 8.4f, 83.2f, 83.2f, 8.5f), B(Pal.C(120, 74, 44)).Vol(0).Ink(0.5f).Fade(0.7f));
                Parchment(p, PaintPath.RoundRect(9.6f, 9.6f, 80.8f, 80.8f, 7.6f), 0.7f);
                float[] cx = { 9, 91, 9, 91 };
                float[] cy = { 91, 91, 9, 9 };
                for (int i = 0; i < 4; i++)
                {
                    float dx = cx[i] < 50 ? 1 : -1;
                    float dy = cy[i] < 50 ? 1 : -1;
                    DrawLeaf(p, cx[i], cy[i], cx[i] + dx * 13, cy[i] + dy * 1.5f, 2.8f, Pal.Leaf, 1, 0.5f);
                    DrawLeaf(p, cx[i], cy[i], cx[i] + dx * 1.5f, cy[i] + dy * 13, 2.8f, Pal.LeafLight, 1, 0.5f);
                    DrawFlower(p, cx[i], cy[i], 6.8f, 5, Pal.C(255, 252, 244), Pal.Honey, 18 + i * 36, 0.72f);
                    if (i < 2) DrawStrawberry(p, cx[i] + dx * 8.4f, cy[i] - 4f, 3.7f, Pal.Strawberry, Pal.Honey, dx * 16);
                }
            });
            Ui("card", 160, 160, 44, p =>
            {
                p.Fill(PaintPath.RoundRect(3, 2, 94, 94, 17), B(Pal.C(196, 150, 100)).Vol(0).Ink(1.2f).Fade(0.75f));
                Parchment(p, PaintPath.RoundRect(3, 5, 94, 92, 17), 1.5f);
                p.Stroke(PaintPath.RoundRect(7.5f, 9.5f, 85, 83, 13), 0.9f, Pal.C(226, 180, 122), 0.7f);
            });
            Ui("card_sel", 160, 160, 44, p =>
            {
                p.Fill(PaintPath.RoundRect(2, 2, 96, 96, 18), B(Pal.Leaf).Vol(0.4f).Ink(1.5f));
                Parchment(p, PaintPath.RoundRect(8, 8, 84, 84, 13), 1.1f);
            });
            Ui("card_dark", 160, 160, 44, p =>
            {
                p.Fill(PaintPath.RoundRect(3, 3, 94, 94, 17), B(Pal.C(226, 202, 164), Pal.C(212, 184, 142)).Vol(0.2f).Wash(0.5f).Ink(1.3f).Fade(0.95f));
            });
            Ui("btn_green", 224, 136, 52, p => Button(p, Pal.C(124, 186, 74)));
            Ui("btn_red", 224, 136, 52, p => Button(p, Pal.C(226, 74, 74)));
            Ui("btn_gold", 224, 136, 52, p => Button(p, Pal.C(248, 190, 70)));
            Ui("btn_wood", 224, 136, 52, p => Button(p, Pal.C(198, 138, 84)));
            Ui("btn_grey", 224, 136, 52, p => Button(p, Pal.C(196, 186, 170)));
            Ui("round_wood", 192, 192, 0, p => RoundButton(p, Pal.C(206, 148, 92)));
            Ui("round_red", 192, 192, 0, p => RoundButton(p, Pal.C(228, 82, 78)));
            Ui("round_green", 192, 192, 0, p => RoundButton(p, Pal.C(134, 192, 82)));
            Ui("round_gold", 192, 192, 0, p => RoundButton(p, Pal.C(250, 200, 92)));
            Ui("round_cream", 192, 192, 0, p => RoundButton(p, Pal.C(250, 230, 190)));
            SpriteSpec rb = Add("ui_ribbon", 512, 144, 5.12f, 0.5f, 0.5f, p =>
            {
                p.Fill(PaintPath.Poly(1, 3, 6.5f, 11.5f, 1, 20, 18, 20, 18, 3), B(Pal.StrawberryDark, Pal.Dark(Pal.StrawberryDark, 0.15f)).Vol(0.4f).Ink(0.55f));
                p.Fill(PaintPath.Poly(99, 3, 93.5f, 11.5f, 99, 20, 82, 20, 82, 3), B(Pal.StrawberryDark, Pal.Dark(Pal.StrawberryDark, 0.15f)).Vol(0.4f).Ink(0.55f));
                p.Fill(PaintPath.RoundRect(10, 5.8f, 80, 20, 3.2f), B(Pal.Light(Pal.Strawberry, 0.08f), Pal.C(204, 40, 48)).Vol(0.45f).Wash(0.6f).Ink(0.65f));
                p.Stroke(PaintPath.RoundRect(11.6f, 7.4f, 76.8f, 16.8f, 2.3f), 0.4f, Pal.C(255, 226, 150), 0.85f);
            });
            rb.Border = new Vector4(150, 40, 150, 40);
            Ui("pill", 160, 88, 42, p =>
            {
                p.Fill(PaintPath.RoundRect(2, 1.5f, 96, 51, 25), B(Pal.C(124, 78, 48)).Vol(0.3f).Ink(1.2f).Fade(0.95f));
                Parchment(p, PaintPath.RoundRect(5, 5, 90, 45, 22), 1f);
            });
            Ui("bar_bg", 96, 48, 22, p => p.Fill(PaintPath.RoundRect(2, 2, 96, 46, 23), B(Pal.C(150, 104, 70), Pal.C(196, 150, 104)).Vol(0f).Wash(0.3f).Ink(2.4f)));
            Ui("bar_fill", 96, 48, 22, p => p.Fill(PaintPath.RoundRect(5, 5, 90, 40, 20), B(Pal.C(178, 222, 98), Pal.C(118, 180, 66)).Vol(0.6f).Wash(0.4f).Ink(1f)));
            Ui("bar_fill_gold", 96, 48, 22, p => p.Fill(PaintPath.RoundRect(5, 5, 90, 40, 20), B(Pal.C(255, 222, 110), Pal.C(242, 164, 52)).Vol(0.6f).Wash(0.4f).Ink(1f)));
            Ui("bar_fill_blue", 96, 48, 22, p => p.Fill(PaintPath.RoundRect(5, 5, 90, 40, 20), B(Pal.C(160, 216, 242), Pal.C(92, 164, 212)).Vol(0.6f).Wash(0.4f).Ink(1f)));
            Ui("knob", 112, 112, 0, p => { DrawFlower(p, 50, 50, 46, 5, Pal.C(255, 252, 244), Pal.Honey, 18, 0.72f); });
            Ui("tab", 192, 112, 46, p =>
            {
                p.Fill(PaintPath.RoundRect(3, -14, 94, 68, 15), B(Pal.C(206, 160, 108), Pal.C(186, 138, 88)).Vol(0.4f).Wash(0.5f).Ink(1.2f));
            });
            Ui("tab_on", 192, 112, 46, p =>
            {
                p.Fill(PaintPath.RoundRect(3, -14, 94, 70, 15), B(Pal.C(255, 246, 222), Pal.C(252, 236, 202)).Vol(0.35f).Wash(0.4f).Ink(1.4f));
                p.Stroke(PaintPath.Open(12, 49, 88, 49), 2.2f, Pal.Strawberry, 0.9f);
            });
            Ui("letter", 512, 640, 150, p =>
            {
                float h = p.LogicalHeight;
                p.Fill(PaintPath.Smooth(4, 5, 3, h * 0.35f, 5, h * 0.7f, 4, h - 5, 30, h - 3.5f, 70, h - 5.5f, 96, h - 4, 95, h * 0.68f, 97, h * 0.33f, 95, 5, 68, 3.5f, 32, 5.5f), B(Pal.C(255, 248, 226), Pal.C(248, 228, 188)).Vol(0.45f).Wash(0.8f).Ink(0.8f));
                p.Stroke(PaintPath.RoundRect(8.5f, 8.5f, 83, h - 17, 4), 0.45f, Pal.C(206, 150, 96), 0.8f);
                p.Stroke(PaintPath.RoundRect(9.8f, 9.8f, 80.4f, h - 19.6f, 3.4f), 0.25f, Pal.C(206, 150, 96), 0.7f);
                for (int i = 0; i < 4; i++)
                {
                    float x = i % 2 == 0 ? 10 : 90;
                    float y = i < 2 ? h - 10 : 10;
                    float dx = i % 2 == 0 ? 1 : -1;
                    float dy = i < 2 ? -1 : 1;
                    for (int k = 0; k < 4; k++)
                    {
                        DrawLeaf(p, x + dx * k * 4.5f, y, x + dx * (k * 4.5f + 5), y + dy * (k % 2 == 0 ? 3.4f : -2.6f), 1.7f, k % 2 == 0 ? Pal.Leaf : Pal.LeafLight, 0.4f, 0.35f);
                        DrawLeaf(p, x, y + dy * k * 4.5f, x + dx * (k % 2 == 0 ? 3.4f : -2.6f), y + dy * (k * 4.5f + 5), 1.7f, k % 2 == 0 ? Pal.LeafLight : Pal.Leaf, 0.4f, 0.35f);
                    }
                    DrawFlower(p, x, y, 5, 5, Pal.C(255, 252, 244), Pal.Honey, 18 + i * 20, 0.72f);
                    DrawStrawberry(p, x + dx * 9.5f, y + dy * 5.4f, 3.4f, Pal.Strawberry, Pal.Honey, dx * 15);
                }
            });
            Ui("speech", 320, 224, 76, p =>
            {
                float h = p.LogicalHeight;
                Wood(p, 1.5f, 1.5f, 97, h - 3, 14, Pal.C(178, 118, 70), 1.1f);
                Parchment(p, PaintPath.RoundRect(5.5f, 5.5f, 89, h - 11, 10.5f), 0.8f);
                p.Stroke(PaintPath.RoundRect(7.8f, 7.8f, 84.4f, h - 15.6f, 8.6f), 0.5f, Pal.C(226, 180, 122), 0.8f);
            });
            Ui("frame", 256, 256, 60, p =>
            {
                Wood(p, 2, 2, 96, 96, 16, Pal.C(186, 126, 76), 1.4f);
                p.Fill(PaintPath.RoundRect(8, 8, 84, 84, 12), B(Pal.C(206, 230, 178), Pal.C(160, 204, 140)).Vol(0.3f).Wash(1f).Ink(1f));
            });
            Ui("white", 32, 32, 8, p => p.Fill(PaintPath.Poly(-2, -2, 102, -2, 102, 102, -2, 102), B(Color.white).Vol(0).Wash(0).NoInk()));
            specs["ui_white"].Grain = 0f;
            Ui("soft", 128, 128, 0, p => p.Glow(50, 50, 50, 50, Color.white, 1f, 1.4f));
            specs["ui_soft"].Grain = 0f;
            Ui("badge", 80, 80, 0, p => { p.Fill(PaintPath.Ellipse(50, 50, 44, 44), B(Pal.C(240, 74, 74), Pal.C(206, 40, 50)).Vol(0.7f).Ink(4f, Pal.Cream)); });
            Ui("logo", 1024, 448, 0, DrawLogoFrame);

            // Symbole
            Icon("laden", p => { Mini(p, DrawShopIcon); });
            Icon("scheune", p =>
            {
                Color red = Pal.C(206, 78, 62);
                p.Fill(PaintPath.Poly(14, 10, 14, 48, 28, 70, 50, 82, 72, 70, 86, 48, 86, 10), B(red, Pal.Dark(red, 0.1f)).Vol(0.6f).Ink(2.2f));
                p.Stroke(PaintPath.Open(8, 46, 25, 72, 50, 87, 75, 72, 92, 46), 7f, StorybookPainter.InkFor(Pal.Wood));
                p.Stroke(PaintPath.Open(8, 46, 25, 72, 50, 87, 75, 72, 92, 46), 4.6f, Pal.C(166, 108, 74));
                p.Fill(PaintPath.RoundRect(32, 10, 36, 34, 1), B(Pal.Cream).Ink(1.6f));
                p.Stroke(PaintPath.Open(34, 12, 66, 42), 4f, red);
                p.Stroke(PaintPath.Open(66, 12, 34, 42), 4f, red);
                p.Fill(PaintPath.Heart(50, 60, 7), B(Pal.Cream).Ink(1f));
            });
            Icon("quest", p =>
            {
                p.Fill(PaintPath.Poly(8, 20, 8, 78, 50, 70, 92, 78, 92, 20, 50, 12), B(Pal.C(196, 78, 70), Pal.C(158, 52, 54)).Vol(0.6f).Ink(2.2f));
                p.Fill(PaintPath.Smooth(13, 26, 13, 80, 32, 82, 50, 74, 50, 20, 32, 28), B(Pal.Cream, Pal.C(244, 226, 190)).Vol(0.4f).Ink(1.6f));
                p.Fill(PaintPath.Smooth(87, 26, 87, 80, 68, 82, 50, 74, 50, 20, 68, 28), B(Pal.Cream, Pal.C(244, 226, 190)).Vol(0.4f).Ink(1.6f));
                for (int i = 0; i < 3; i++) p.Stroke(PaintPath.Open(20, 66 - i * 11, 32, 67 - i * 11, 44, 63 - i * 11), 2f, Pal.C(186, 140, 100), 0.8f);
                DrawStrawberry(p, 69, 52, 12, Pal.Strawberry, Pal.Honey);
            });
            Icon("karte", p =>
            {
                p.Fill(PaintPath.Poly(8, 18, 8, 78, 36, 86, 64, 78, 92, 86, 92, 26, 64, 16, 36, 26), B(Pal.C(250, 234, 190), Pal.C(232, 206, 150)).Vol(0.4f).Ink(2.2f));
                p.Fill(PaintPath.Poly(36, 26, 36, 86, 64, 78, 64, 16), B(Pal.C(206, 226, 150)).Vol(0.3f).Ink(1.4f));
                p.Stroke(PaintPath.Open(16, 34, 30, 48, 48, 42, 60, 56, 80, 50), 2.6f, Pal.Strawberry, 0.9f);
                p.Fill(PaintPath.Heart(80, 60, 9), B(Pal.Strawberry).Vol(0.7f).Ink(1.4f));
            });
            Icon("einstellungen", p =>
            {
                Color c = Pal.C(206, 162, 108);
                for (int i = 0; i < 8; i++) p.Fill(PaintPath.RoundRect(42, 74, 16, 20, 5).Transform(0, 0, 1, i * 45, 50, 50), B(c).Vol(0.6f).Ink(2f));
                p.Fill(PaintPath.Ellipse(50, 50, 33, 33), B(Pal.Light(c, 0.12f), c).Vol(0.7f).Ink(2f));
                DrawFlower(p, 50, 50, 19, 5, Pal.Cream, Pal.Honey, 18, 0.72f);
            });
            Icon("schliessen", p => { Cross(p, Pal.Cream); });
            Icon("haken", p =>
            {
                p.Stroke(PaintPath.Open(16, 50, 40, 24, 86, 80), 21f, StorybookPainter.InkFor(Pal.Leaf));
                p.Stroke(PaintPath.Open(16, 50, 40, 24, 86, 80), 15f, Pal.C(140, 206, 84));
            });
            Icon("pfeil_r", p => p.Fill(PaintPath.Poly(28, 12, 28, 88, 84, 50), B(Pal.Cream).Vol(0.4f).Ink(3f)));
            Icon("pfeil_l", p => p.Fill(PaintPath.Poly(72, 12, 72, 88, 16, 50), B(Pal.Cream).Vol(0.4f).Ink(3f)));
            Icon("schloss", p =>
            {
                p.Stroke(PaintPath.Open(30, 48, 30, 68, 50, 84, 70, 68, 70, 48), 13f, StorybookPainter.InkFor(Pal.Stone));
                p.Stroke(PaintPath.Open(30, 48, 30, 68, 50, 84, 70, 68, 70, 48), 8.5f, Pal.Stone);
                p.Fill(PaintPath.RoundRect(18, 10, 64, 46, 10), B(Pal.Honey, Pal.HoneyDark).Vol(0.7f).Ink(2.4f));
                p.Fill(PaintPath.Heart(50, 34, 10), B(Pal.WoodDark).Vol(0).NoInk());
            });
            Icon("geschenk", p =>
            {
                p.Fill(PaintPath.RoundRect(16, 10, 68, 46, 4), B(Pal.C(236, 90, 90), Pal.C(204, 50, 60)).Vol(0.6f).Ink(2.2f));
                p.Fill(PaintPath.RoundRect(10, 50, 80, 18, 4), B(Pal.C(246, 116, 110), Pal.C(224, 74, 78)).Vol(0.6f).Ink(2.2f));
                p.Fill(PaintPath.RoundRect(43, 10, 14, 58, 1), B(Pal.Honey).Ink(1.4f));
                p.Fill(PaintPath.Smooth(50, 68, 26, 92, 16, 78, 28, 68), B(Pal.Honey, Pal.HoneyDark).Vol(0.6f).Ink(2f));
                p.Fill(PaintPath.Smooth(50, 68, 74, 92, 84, 78, 72, 68), B(Pal.Honey, Pal.HoneyDark).Vol(0.6f).Ink(2f));
                p.Fill(PaintPath.Ellipse(50, 69, 7, 6), B(Pal.HoneyDark).Ink(1.4f));
            });
            Icon("bauen", p =>
            {
                p.Stroke(PaintPath.Open(22, 12, 62, 62), 14f, StorybookPainter.InkFor(Pal.Wood));
                p.Stroke(PaintPath.Open(22, 12, 62, 62), 9.5f, Pal.WoodLight);
                p.Fill(PaintPath.Poly(40, 72, 58, 88, 88, 60, 74, 44).Transform(0, 0), B(Pal.C(196, 202, 210), Pal.C(140, 148, 160)).Vol(0.7f).Ink(2.4f));
            });
            Icon("hand", p =>
            {
                for (int i = 0; i < 4; i++) p.Fill(PaintPath.RoundRect(26 + i * 12.6f, 42, 13, 42 - Mathf.Abs(i - 1.4f) * 6, 6.5f), B(Pal.Skin).Vol(0.5f).Wash(0.3f).Ink(2.2f));
                p.Fill(PaintPath.Smooth(28, 52, 26, 22, 46, 9, 70, 14, 78, 34, 76, 52), B(Pal.Skin).Vol(0.5f).Wash(0.3f).Ink(2.2f));
                p.Fill(PaintPath.Smooth(30, 38, 12, 54, 8, 46, 22, 24), B(Pal.Skin).Vol(0.5f).Wash(0.3f).Ink(2.2f));
                p.Fill(PaintPath.RoundRect(29, 38, 46, 20, 4), B(Pal.Skin).Vol(0).Wash(0.3f).NoInk());
            });
            Icon("saat", p => { DrawSproutBig(p); });
            Icon("wasser", p =>
            {
                p.Fill(PaintPath.Smooth(50, 94, 70, 58, 78, 34, 66, 12, 50, 7, 34, 12, 22, 34, 30, 58), B(Pal.C(172, 224, 246), Pal.C(78, 158, 214)).Vol(0.8f).Ink(2.4f));
                p.Shine(37, 38, 4.5f, 10, 14, 0.75f);
            });
            Icon("ernte", p =>
            {
                for (int i = 0; i < 4; i++) DrawStrawberry(p, 26 + i * 16, 56 + (i % 2) * 9, 14, Pal.Strawberry, Pal.Honey, i * 12 - 18);
                var b = PaintPath.Smooth(8, 54, 16, 16, 50, 9, 84, 16, 92, 54, 50, 47);
                p.Fill(b, B(Pal.C(230, 176, 108), Pal.C(184, 124, 72)).Vol(0.8f).Ink(2.2f));
                p.PushClip(b);
                for (int r = 0; r < 4; r++) for (int i = 0; i < 9; i++) p.Fill(PaintPath.RoundRect(6 + i * 11 + (r % 2) * 5.5f, 12 + r * 10.5f, 10, 8.6f, 3.6f), B(i % 2 == 0 ? Pal.WoodLight : Pal.C(230, 176, 108)).Vol(0.6f).Ink(1f));
                p.PopClip();
            });
            Icon("verschieben", p =>
            {
                for (int i = 0; i < 4; i++) p.Fill(PaintPath.Poly(43, 50, 43, 72, 32, 72, 50, 94, 68, 72, 57, 72, 57, 50).Transform(0, 0, 1, i * 90, 50, 50), B(Pal.C(150, 204, 236), Pal.C(98, 164, 210)).Vol(0.4f).Ink(1.8f));
                p.Fill(PaintPath.Ellipse(50, 50, 12, 12), B(Pal.Cream).Ink(1.8f));
            });
            Icon("abreissen", p =>
            {
                p.Fill(PaintPath.Poly(24, 66, 30, 10, 70, 10, 76, 66), B(Pal.C(222, 196, 156), Pal.C(186, 150, 106)).Vol(0.6f).Ink(2.3f));
                for (int i = 0; i < 3; i++) p.Stroke(PaintPath.Open(39 + i * 11, 58, 40 + i * 10, 18), 3f, Pal.WoodDark, 0.7f);
                p.Fill(PaintPath.RoundRect(16, 66, 68, 11, 4), B(Pal.C(206, 172, 124)).Vol(0.6f).Ink(2.2f));
                p.Stroke(PaintPath.Open(40, 78, 42, 88, 58, 88, 60, 78), 5f, Pal.WoodDark);
            });
            Icon("plus", p => { p.Fill(PaintPath.RoundRect(40, 12, 20, 76, 6), B(Pal.Cream).Ink(2.6f)); p.Fill(PaintPath.RoundRect(12, 40, 76, 20, 6), B(Pal.Cream).Ink(2.6f)); p.Fill(PaintPath.RoundRect(41.4f, 38, 17.2f, 24, 2), B(Pal.Cream).Vol(0).NoInk()); });
            Icon("minus", p => p.Fill(PaintPath.RoundRect(12, 39, 76, 22, 7), B(Pal.Cream).Ink(2.6f)));
            Icon("lupe", p =>
            {
                p.Stroke(PaintPath.Open(62, 40, 88, 12), 15f, StorybookPainter.InkFor(Pal.Wood));
                p.Stroke(PaintPath.Open(62, 40, 88, 12), 10f, Pal.Wood);
                p.Fill(PaintPath.Ellipse(42, 58, 31, 31), B(Pal.Honey).Ink(2.2f));
                p.Fill(PaintPath.Ellipse(42, 58, 23, 23), B(Pal.C(214, 240, 250)).Vol(0.4f).Ink(1.6f));
                p.Shine(34, 67, 7, 4, 35, 0.8f);
            });
            Icon("sortieren", p => { for (int i = 0; i < 3; i++) p.Fill(PaintPath.RoundRect(14, 68 - i * 26, 72 - i * 20, 16, 7), B(i == 0 ? Pal.C(140, 206, 84) : i == 1 ? Pal.Honey : Pal.C(240, 110, 100)).Vol(0.6f).Ink(2f)); });
            Icon("musik", p =>
            {
                Color c = Pal.C(150, 106, 196);
                p.Stroke(PaintPath.Open(36, 24, 36, 80), 7f, StorybookPainter.InkFor(c));
                p.Stroke(PaintPath.Open(76, 32, 76, 88), 7f, StorybookPainter.InkFor(c));
                p.Fill(PaintPath.Poly(33, 68, 33, 84, 80, 94, 80, 78), B(c).Ink(2f));
                p.Fill(PaintPath.Ellipse(27, 22, 14, 11, 18), B(c).Vol(0.8f).Ink(2.2f));
                p.Fill(PaintPath.Ellipse(67, 30, 14, 11, 18), B(c).Vol(0.8f).Ink(2.2f));
            });
            Icon("natur", p => { DrawLeaf(p, 14, 12, 86, 86, 30, Pal.Leaf, 6, 2.2f); });
            Icon("ton", p =>
            {
                p.Fill(PaintPath.Smooth(20, 26, 26, 34, 28, 62, 50, 84, 72, 62, 74, 34, 80, 26, 50, 22), B(Pal.Honey, Pal.HoneyDark).Vol(0.8f).Ink(2.3f));
                p.Fill(PaintPath.Ellipse(50, 18, 9, 8), B(Pal.HoneyDark).Ink(2f));
                p.Fill(PaintPath.Ellipse(50, 87, 6, 6), B(Pal.Honey).Ink(1.8f));
            });
            Icon("uhr", p =>
            {
                p.Fill(PaintPath.Ellipse(50, 50, 42, 42), B(Pal.Wood).Vol(0.6f).Ink(2.2f));
                p.Fill(PaintPath.Ellipse(50, 50, 33, 33), B(Pal.Cream).Vol(0.3f).Ink(1.6f));
                p.Stroke(PaintPath.Open(50, 50, 50, 73), 5f, Pal.WoodDark);
                p.Stroke(PaintPath.Open(50, 50, 66, 42), 5f, Pal.WoodDark);
                p.Fill(PaintPath.Ellipse(50, 50, 5, 5), B(Pal.Strawberry).Ink(1f));
            });
            Icon("herz", p => { p.Fill(PaintPath.Heart(50, 50, 40), B(Pal.C(246, 90, 104), Pal.C(214, 44, 66)).Vol(0.85f).Ink(2.6f)); p.Shine(28, 66, 6, 10, 35, 0.6f); });
            Icon("brief", p =>
            {
                p.Fill(PaintPath.RoundRect(8, 18, 84, 62, 5), B(Pal.Cream, Pal.C(244, 224, 186)).Vol(0.5f).Ink(2.4f));
                p.Stroke(PaintPath.Open(10, 22, 40, 50), 2f, Pal.Wood, 0.8f);
                p.Stroke(PaintPath.Open(90, 22, 60, 50), 2f, Pal.Wood, 0.8f);
                p.Fill(PaintPath.Poly(9, 78, 91, 78, 50, 40), B(Pal.C(255, 250, 236), Pal.C(246, 228, 194)).Vol(0.3f).Ink(2.2f));
                p.Fill(PaintPath.Heart(50, 48, 12), B(Pal.Strawberry).Vol(0.7f).Ink(1.8f));
            });
            Icon("fest", p =>
            {
                for (int i = 0; i < 5; i++)
                {
                    float x = 10 + i * 20;
                    float y = 74 - Mathf.Sin(i / 4f * Mathf.PI) * 18;
                    p.Fill(PaintPath.Poly(x - 9, y, x + 9, y, x, y - 28), B(i % 3 == 0 ? Pal.Strawberry : i % 3 == 1 ? Pal.Honey : Pal.C(130, 190, 90)).Vol(0.5f).Ink(1.8f));
                }
                p.Stroke(PaintPath.Open(2, 78, 30, 60, 50, 56, 70, 60, 98, 78), 3f, Pal.WoodDark);
                Sparkle(p, 50, 86, 9, Pal.Honey);
            });
            Icon("erfolg", p =>
            {
                p.Stroke(PaintPath.Ellipse(50, 66, 38, 17), 6f, StorybookPainter.InkFor(Pal.Honey));
                p.Stroke(PaintPath.Ellipse(50, 66, 38, 17), 3.6f, Pal.HoneyDark);
                p.Fill(PaintPath.Smooth(24, 86, 28, 54, 50, 40, 72, 54, 76, 86, 50, 82), B(Pal.C(255, 222, 110), Pal.HoneyDark).Vol(0.8f).Ink(2.3f));
                p.Fill(PaintPath.RoundRect(45, 22, 10, 22, 2), B(Pal.HoneyDark).Ink(1.8f));
                p.Fill(PaintPath.RoundRect(28, 10, 44, 14, 4), B(Pal.Wood).Vol(0.6f).Ink(2.2f));
                p.Fill(PaintPath.Star(50, 66, 12, 6, 5), B(Pal.Cream).Ink(1.2f));
            });
            Icon("profil", p => StrawHat(p, 50, 34, 47));
            Icon("download", p =>
            {
                p.Fill(PaintPath.Poly(40, 90, 60, 90, 60, 54, 80, 54, 50, 24, 20, 54, 40, 54), B(Pal.C(160, 214, 98), Pal.Leaf).Vol(0.6f).Ink(2.4f));
                p.Fill(PaintPath.RoundRect(14, 8, 72, 13, 5), B(Pal.Wood).Vol(0.6f).Ink(2.2f));
            });
            Icon("lager", p =>
            {
                p.Fill(PaintPath.RoundRect(12, 12, 76, 50, 4), B(Pal.WoodLight, Pal.Wood).Vol(0.6f).Ink(2.3f));
                p.Stroke(PaintPath.Open(14, 37, 86, 37), 2.2f, Pal.WoodDark, 0.7f);
                p.Fill(PaintPath.RoundRect(7, 60, 86, 20, 5), B(Pal.Light(Pal.Wood, 0.2f), Pal.Wood).Vol(0.6f).Ink(2.3f));
                p.Fill(PaintPath.RoundRect(42, 48, 16, 18, 3), B(Pal.Honey, Pal.HoneyDark).Vol(0.6f).Ink(1.8f));
            });
            Icon("drehen", p =>
            {
                p.Stroke(PaintPath.Open(82, 50, 74, 26, 50, 16, 24, 28, 17, 52, 30, 76, 54, 82), 15f, StorybookPainter.InkFor(Pal.Leaf));
                p.Stroke(PaintPath.Open(82, 50, 74, 26, 50, 16, 24, 28, 17, 52, 30, 76, 54, 82), 9.5f, Pal.C(140, 206, 84));
                p.Fill(PaintPath.Poly(52, 98, 52, 64, 82, 81), B(Pal.C(140, 206, 84)).Vol(0.4f).Ink(2.4f));
            });
            Icon("haus", p =>
            {
                p.Fill(PaintPath.RoundRect(20, 10, 60, 44, 3), B(Pal.Cream).Vol(0.4f).Ink(2.2f));
                p.Fill(PaintPath.Poly(6, 50, 50, 92, 94, 50), B(Pal.C(222, 92, 72), Pal.C(190, 62, 54)).Vol(0.6f).Ink(2.4f));
                p.Fill(PaintPath.RoundRect(40, 10, 20, 28, 9), B(Pal.Wood).Vol(0.6f).Ink(1.8f));
            });
            Icon("futter", p =>
            {
                p.Fill(PaintPath.Poly(10, 46, 90, 46, 78, 14, 22, 14), B(Pal.WoodLight, Pal.Wood).Vol(0.6f).Ink(2.3f));
                for (int i = 0; i < 16; i++) p.Fill(PaintPath.Ellipse(18 + (i % 8) * 9.2f, 50 + (i / 8) * 7, 5.5f, 4f, i * 30), B(i % 3 == 0 ? Pal.LeafLight : i % 3 == 1 ? Pal.Honey : Pal.HoneyDark).Vol(0.5f).Ink(1.1f));
            });
            Icon("gefragt", p => { p.Fill(PaintPath.Star(50, 50, 47, 35, 11), B(Pal.C(255, 206, 80), Pal.C(244, 140, 50)).Vol(0.6f).Ink(2.2f)); p.Fill(PaintPath.Heart(50, 49, 19), B(Pal.Strawberry).Vol(0.6f).Ink(1.8f)); });
            Icon("zone_1", p => { DrawStrawberry(p, 50, 44, 32, Pal.Strawberry, Pal.Honey); });
            Icon("handschlag", p => { p.Fill(PaintPath.Heart(50, 50, 38), B(Pal.C(255, 200, 150), Pal.C(240, 150, 110)).Vol(0.8f).Ink(2.4f)); DrawFlower(p, 50, 52, 18, 5, Pal.Cream, Pal.Honey, 18, 0.72f); });
        }

        private static void Cross(StorybookPainter p, Color c)
        {
            p.Stroke(PaintPath.Open(22, 22, 78, 78), 21f, StorybookPainter.InkFor(c));
            p.Stroke(PaintPath.Open(78, 22, 22, 78), 21f, StorybookPainter.InkFor(c));
            p.Stroke(PaintPath.Open(22, 22, 78, 78), 14.5f, c);
            p.Stroke(PaintPath.Open(78, 22, 22, 78), 14.5f, c);
        }

        private static void Mini(StorybookPainter p, Action<StorybookPainter> d) { d(p); }

        private static void DrawShopIcon(StorybookPainter p)
        {
            p.Fill(PaintPath.RoundRect(16, 10, 68, 50, 3), B(Pal.Cream, Pal.C(244, 220, 178)).Vol(0.4f).Ink(2.2f));
            p.Fill(PaintPath.RoundRect(24, 10, 20, 34, 2), B(Pal.Wood).Vol(0.6f).Ink(1.6f));
            p.Fill(PaintPath.RoundRect(52, 22, 25, 20, 2), B(Pal.C(178, 222, 240)).Vol(0.4f).Ink(1.6f));
            for (int i = 0; i < 5; i++)
            {
                float x = 8 + i * 17f;
                var strip = new PaintPath().MoveTo(x + 2 + (2 - i) * 1.5f, 88).LineTo(x + 15 + (2 - i) * 1.5f, 88).LineTo(x + 17, 60).QuadTo(x + 16, 48, x + 8.5f, 48).QuadTo(x + 1, 48, x, 60);
                p.Fill(strip, B(i % 2 == 0 ? Pal.Strawberry : Pal.Cream).Vol(0.5f).Ink(1.8f));
            }
        }

        private static void DrawSproutBig(StorybookPainter p)
        {
            p.Fill(PaintPath.Smooth(14, 14, 24, 28, 50, 34, 76, 28, 86, 14, 50, 8), B(Pal.Soil, Pal.SoilDark).Vol(0.8f).Ink(2.2f));
            Stem(p, 50, 28, 50, 58, 5, Pal.Leaf, 2);
            p.Fill(PaintPath.Leaf(50, 54, 14, 84, 15, 4), B(Pal.LeafLight, Pal.Leaf).Vol(0.6f).Ink(2f));
            p.Fill(PaintPath.Leaf(50, 54, 88, 90, 16, -4), B(Pal.LeafLight, Pal.Leaf).Vol(0.6f).Ink(2f));
        }

        private static void DrawLogoFrame(StorybookPainter p)
        {
            float h = p.LogicalHeight;
            // Holzschild an Ranken
            p.Fill(PaintPath.Smooth(6, 9, 5, h * 0.5f, 7, h - 9, 28, h - 5.5f, 50, h - 4, 72, h - 5.5f, 93, h - 9, 95, h * 0.5f, 94, 9, 72, 5.5f, 50, 4.5f, 28, 5.5f), B(Pal.C(200, 140, 86), Pal.C(162, 104, 62)).Vol(0.6f).Ink(0.7f));
            for (int i = 0; i < 5; i++) p.Taper(PaintPath.Open(9, 12 + i * 5, 40, 11 + i * 5.2f, 70, 13 + i * 4.8f, 91, 12 + i * 5), 0.35f, 0.2f, Pal.WoodDark, 0.4f);
            p.Fill(PaintPath.Smooth(9.5f, 12, 8.5f, h * 0.5f, 10.5f, h - 12, 50, h - 7.4f, 89.5f, h - 12, 91.5f, h * 0.5f, 90.5f, 12, 50, 8), B(Pal.C(255, 246, 220), Pal.C(250, 228, 186)).Vol(0.35f).Wash(0.8f).Ink(0.55f));
            for (int s = 0; s < 2; s++)
            {
                float x = s == 0 ? 8 : 92;
                float d = s == 0 ? 1 : -1;
                for (int i = 0; i < 9; i++)
                {
                    float yy = 5 + i * (h - 10) / 8f;
                    DrawLeaf(p, x, yy, x + d * (i % 2 == 0 ? 6 : -4), yy + 3.4f, 1.8f, i % 2 == 0 ? Pal.Leaf : Pal.LeafLight, 0.4f, 0.35f);
                }
                DrawFlower(p, x, h - 8, 4.6f, 5, Pal.C(255, 252, 244), Pal.Honey, 18, 0.72f);
                DrawFlower(p, x + d * 1, 8, 4, 5, Pal.C(255, 252, 244), Pal.Honey, 40, 0.72f);
                DrawFlower(p, x - d * 1.6f, h * 0.5f, 3.2f, 5, Pal.C(250, 170, 190), Pal.Honey, 0, 0.72f);
                DrawStrawberry(p, x + d * 5.5f, h - 11.5f, 3.6f, Pal.Strawberry, Pal.Honey, d * 14);
                DrawStrawberry(p, x + d * 5.5f, 10, 3.4f, Pal.Strawberry, Pal.Honey, d * 14);
            }
        }
    }
}
