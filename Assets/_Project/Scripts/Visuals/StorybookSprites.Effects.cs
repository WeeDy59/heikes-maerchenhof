using System;
using UnityEngine;

namespace HeikesMaerchenhof
{
    public static partial class StorybookSpriteGenerator
    {
        private static void Fx(string key, int size, float world, Action<StorybookPainter> d) { Add("fx_" + key, size, size, world, 0.5f, 0.5f, d); }

        private static void RegisterEffects()
        {
            Fx("bluete_rosa", 64, 0.22f, p => Petal(p, Pal.C(255, 176, 200)));
            Fx("bluete_weiss", 64, 0.22f, p => Petal(p, Pal.C(255, 250, 240)));
            Fx("bluete_rot", 64, 0.22f, p => Petal(p, Pal.C(240, 90, 100)));
            Fx("blatt", 64, 0.24f, p => DrawLeaf(p, 14, 14, 86, 86, 28, Pal.C(236, 150, 60), 6, 3f));
            Fx("blatt_gruen", 64, 0.2f, p => DrawLeaf(p, 14, 14, 86, 86, 28, Pal.Leaf, 6, 3f));
            Fx("herz", 80, 0.3f, p => { p.Fill(PaintPath.Heart(50, 50, 40), B(Pal.C(252, 110, 130), Pal.C(226, 56, 86)).Vol(0.8f).Ink(4f)); p.Shine(30, 66, 6, 10, 35, 0.7f); });
            Fx("funkel", 80, 0.34f, p => Sparkle(p, 50, 50, 42, Pal.C(255, 240, 170)));
            Fx("tropfen", 64, 0.16f, p => { p.Fill(PaintPath.Smooth(50, 94, 70, 56, 76, 34, 50, 8, 24, 34, 30, 56), B(Pal.C(190, 232, 250), Pal.C(96, 174, 224)).Vol(0.7f).Ink(4f)); p.Shine(38, 38, 6, 11, 10, 0.8f); });
            Fx("rauch", 128, 0.6f, p => p.Fill(PaintPath.Cloud(50, 50, 40, 36, 8, 0.12f, 3), B(Pal.C(250, 246, 240), Pal.C(224, 216, 212)).Vol(0.6f).NoInk().Fade(0.8f)));
            Fx("schnee", 48, 0.12f, p => p.Glow(50, 50, 50, 50, Color.white, 1f, 0.7f));
            Fx("flocke", 96, 0.3f, p =>
            {
                for (int k = 0; k < 2; k++)
                {
                    float w = k == 0 ? 15f : 7f;
                    Color c = k == 0 ? Pal.C(146, 188, 236) : Color.white;
                    for (int i = 0; i < 6; i++)
                    {
                        float a = i * Mathf.PI / 3f;
                        float x = Mathf.Cos(a), y = Mathf.Sin(a);
                        p.Stroke(PaintPath.Open(50, 50, 50 + x * 40, 50 + y * 40), w, c, 1f);
                        foreach (float s in new[] { -0.7f, 0.7f })
                            p.Stroke(PaintPath.Open(50 + x * 22, 50 + y * 22, 50 + x * 22 + Mathf.Cos(a + s) * 15, 50 + y * 22 + Mathf.Sin(a + s) * 15), w * 0.8f, c, 1f);
                    }
                }
            });
            Fx("staub", 64, 0.3f, p => p.Glow(50, 50, 48, 48, Pal.C(206, 160, 110), 0.8f, 1f));
            Fx("falter_1", 96, 0.34f, p => ButterflyShape(p, 50, 48, 38, Pal.C(255, 190, 90), Pal.C(240, 120, 80)));
            Fx("falter_2", 96, 0.32f, p => ButterflyShape(p, 50, 48, 38, Pal.C(160, 206, 250), Pal.C(100, 140, 226)));
            Fx("falter_3", 96, 0.32f, p => ButterflyShape(p, 50, 48, 38, Pal.C(255, 180, 210), Pal.C(226, 110, 170)));
            Fx("biene", 96, 0.26f, p => DrawBee(p, 50, 44, 28));
            Fx("gluehwurm", 64, 0.3f, p => { p.Glow(50, 50, 50, 50, Pal.C(255, 246, 150), 0.95f, 1.8f); p.Glow(50, 50, 16, 16, Color.white, 1f, 0.6f); });
            Fx("licht", 192, 2.4f, p => p.Glow(50, 50, 50, 50, Pal.C(255, 214, 120), 0.75f, 1.5f));
            Fx("wolkenschatten", 256, 7f, p => { p.Glow(38, 50, 38, 22, Pal.C(40, 66, 60), 0.34f, 0.8f); p.Glow(64, 54, 36, 24, Pal.C(40, 66, 60), 0.34f, 0.8f); p.Glow(52, 44, 40, 18, Pal.C(40, 66, 60), 0.3f, 0.8f); });
            Fx("vogel", 96, 0.5f, p => { p.Taper(PaintPath.Open(50, 46, 32, 64, 8, 58), 9f, 2f, Pal.C(96, 78, 84)); p.Taper(PaintPath.Open(50, 46, 68, 64, 92, 58), 9f, 2f, Pal.C(96, 78, 84)); });
            Fx("ring", 160, 1f, p => { p.Stroke(PaintPath.Ellipse(50, 50, 40, 40), 7f, Pal.C(255, 246, 200), 0.95f); });
            Diamond("feld_ok", Pal.C(170, 230, 110), Pal.C(70, 140, 50), 0.62f);
            Diamond("feld_nein", Pal.C(246, 120, 100), Pal.C(180, 40, 40), 0.62f);
            Diamond("feld_wahl", Pal.C(255, 240, 150), Pal.C(240, 170, 50), 0.45f);
            Add("fx_feld_raster", 192, 96, 1.41421f, 0.5f, 0.5f, p => p.Stroke(DiamondPath(1.4f), 1.1f, Pal.C(255, 252, 226), 0.55f));
            Fx("regen", 64, 0.5f, p => p.Taper(PaintPath.Open(56, 96, 44, 4), 1.4f, 4f, Pal.C(196, 226, 246), 0.75f));
            Fx("blase", 160, 0.86f, p =>
            {
                p.Fill(PaintPath.Smooth(50, 3, 40, 20, 14, 28, 7, 56, 20, 86, 50, 95, 80, 86, 93, 56, 86, 28, 60, 20), B(Pal.C(255, 252, 240), Pal.C(248, 234, 208)).Vol(0.4f).Wash(0.4f).Ink(2.6f));
            });
            Fx("overlay", 16, 1f, p => p.Fill(PaintPath.Poly(-9, -9, 109, -9, 109, 109, -9, 109), B(Color.white).Vol(0).Wash(0).NoInk()));
            specs["fx_overlay"].Grain = 0f;
            Add("fx_schatten", 128, 64, 0.8f, 0.5f, 0.5f, p => p.GroundShadow(50, 25, 48, 23, 0.5f));
        }

        private static void Petal(StorybookPainter p, Color c)
        {
            p.Fill(PaintPath.Smooth(50, 8, 20, 40, 26, 78, 46, 90, 52, 80, 62, 90, 80, 72, 78, 38), B(Pal.Light(c, 0.2f), c).Vol(0.6f).Ink(3f));
        }

        private static PaintPath DiamondPath(float inset) { return PaintPath.Poly(inset * 2f, 25, 50, 50 - inset, 100 - inset * 2f, 25, 50, inset); }

        private static void Diamond(string key, Color fill, Color line, float alpha)
        {
            Add("fx_" + key, 192, 96, 1.41421f, 0.5f, 0.5f, p => p.Fill(DiamondPath(1.6f), B(fill).Vol(0).Wash(0).Ink(1.6f, line).Fade(alpha)));
        }
    }
}
