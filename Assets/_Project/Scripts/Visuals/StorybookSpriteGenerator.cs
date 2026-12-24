using System;
using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Beschreibt eine generierte Illustration (Größe, Weltmaß, Ankerpunkt, Malroutine).</summary>
    public sealed class SpriteSpec
    {
        public string Key;
        public int W;
        public int H;
        public float WorldWidth = 1f;
        public Vector2 Pivot = new Vector2(0.5f, 0.5f);
        public Vector4 Border;
        public float Grain = 1f;
        public Action<StorybookPainter> Draw;

        public float PixelsPerUnit { get { return W / WorldWidth; } }
    }

    /// <summary>Warme, leuchtende Farbpalette des Erdbeertals.</summary>
    public static class Pal
    {
        public static readonly Color Strawberry = C(222, 48, 52);
        public static readonly Color StrawberryDark = C(168, 28, 42);
        public static readonly Color Cream = C(255, 246, 224);
        public static readonly Color Honey = C(247, 190, 66);
        public static readonly Color HoneyDark = C(214, 140, 40);
        public static readonly Color Leaf = C(112, 178, 68);
        public static readonly Color LeafLight = C(158, 204, 92);
        public static readonly Color LeafDark = C(68, 132, 60);
        public static readonly Color Moss = C(120, 146, 62);
        public static readonly Color Wood = C(172, 112, 62);
        public static readonly Color WoodLight = C(212, 158, 98);
        public static readonly Color WoodDark = C(112, 68, 40);
        public static readonly Color Sky = C(150, 208, 236);
        public static readonly Color Lavender = C(166, 132, 212);
        public static readonly Color Soil = C(134, 88, 58);
        public static readonly Color SoilDark = C(96, 60, 42);
        public static readonly Color Skin = C(255, 220, 190);
        public static readonly Color Ink = C(84, 50, 34);
        public static readonly Color Stone = C(182, 176, 164);
        public static readonly Color Water = C(112, 190, 220);

        public static Color C(int r, int g, int b) { return new Color(r / 255f, g / 255f, b / 255f, 1f); }
        public static Color Mix(Color a, Color b, float t) { return Color.Lerp(a, b, t); }
        public static Color Light(Color c, float t) { return Color.Lerp(c, new Color(1f, 0.97f, 0.86f), t); }
        public static Color Dark(Color c, float t) { return Color.Lerp(c, new Color(0.20f, 0.11f, 0.12f), t); }
    }

    /// <summary>
    /// Malt Rahmen, Knöpfe, Symbole und Effekte. Fertige PNGs liegen in Art/Generated; fehlt eines,
    /// malt diese Klasse es im Editor oder zur Laufzeit neu. Die Welt selbst liegt als 3D-gerendertes Bildmaterial in Art/World.
    /// </summary>
    public static partial class StorybookSpriteGenerator
    {
        /// <summary>Wird erhöht, wenn sich Illustrationen ändern; der Generator malt dann neu.</summary>
        public const int ArtVersion = 1;

        private static Dictionary<string, SpriteSpec> specs;

        public static IEnumerable<SpriteSpec> AllSpecs
        {
            get
            {
                EnsureSpecs();
                return specs.Values;
            }
        }

        public static bool TryGetSpec(string key, out SpriteSpec spec)
        {
            EnsureSpecs();
            return specs.TryGetValue(key, out spec);
        }

        private static void EnsureSpecs()
        {
            if (specs != null) return;
            specs = new Dictionary<string, SpriteSpec>();
            RegisterCurrencies();
            RegisterInterface();
            RegisterEffects();
        }

        private static SpriteSpec Add(string key, int w, int h, float worldWidth, float px, float py, Action<StorybookPainter> draw)
        {
            var s = new SpriteSpec
            {
                Key = key, W = w, H = h, WorldWidth = worldWidth, Pivot = new Vector2(px, py), Draw = draw
            };
            specs[key] = s;
            return s;
        }

        public static int StableHash(string s)
        {
            unchecked
            {
                int h = 23;
                foreach (char c in s) h = h * 31 + c;
                return h & 0x7FFFFFFF;
            }
        }

        public static Color32[] Paint(SpriteSpec spec)
        {
            var p = new StorybookPainter(spec.W, spec.H, StableHash(spec.Key) % 100000);
            spec.Draw(p);
            return p.Finish(spec.Grain);
        }

        /// <summary>Malt ein Bild direkt zur Laufzeit.</summary>
        public static Sprite CreateRuntimeSprite(string key)
        {
            SpriteSpec spec;
            if (!TryGetSpec(key, out spec)) return null;
            var tex = new Texture2D(spec.W, spec.H, TextureFormat.RGBA32, false)
            {
                name = key, wrapMode = TextureWrapMode.Clamp, filterMode = FilterMode.Bilinear
            };
            tex.SetPixels32(Paint(spec));
            tex.Apply(false, true);
            var sprite = Sprite.Create(tex, new Rect(0, 0, spec.W, spec.H), spec.Pivot, spec.PixelsPerUnit, 0,
                SpriteMeshType.FullRect, spec.Border);
            sprite.name = key;
            return sprite;
        }

        // ------------------------------------------------------------------ gemeinsame Malbausteine

        private static Brush B(Color c) { return new Brush(c); }
        private static Brush B(Color top, Color bottom) { return new Brush(top, bottom); }

        private static void Stem(StorybookPainter p, float x0, float y0, float x1, float y1, float w, Color c, float bend = 2f)
        {
            float mx = (x0 + x1) * 0.5f + bend;
            float my = (y0 + y1) * 0.5f;
            var path = PaintPath.Open(x0, y0, mx, my, x1, y1);
            p.Taper(path, w + 1.3f, w * 0.7f + 1.1f, StorybookPainter.InkFor(c), 0.85f);
            p.Taper(path, w, w * 0.7f, c);
        }

        private static void DrawLeaf(StorybookPainter p, float x0, float y0, float x1, float y1, float width, Color c, float bend = 0f, float ink = 0.8f)
        {
            p.Fill(PaintPath.Leaf(x0, y0, x1, y1, width, bend), B(Pal.Light(c, 0.12f), Pal.Dark(c, 0.10f)).Ink(ink));
            var d = new Vector2(x1 - x0, y1 - y0);
            Vector2 n = new Vector2(-d.y, d.x).normalized * bend * 0.45f;
            p.Taper(PaintPath.Open(x0 + d.x * 0.12f, y0 + d.y * 0.12f, x0 + d.x * 0.5f + n.x, y0 + d.y * 0.5f + n.y,
                x0 + d.x * 0.85f, y0 + d.y * 0.85f), 0.8f, 0.3f, Pal.Light(c, 0.5f), 0.6f);
        }

        private static void DrawFlower(StorybookPainter p, float cx, float cy, float r, int petals, Color petal, Color center, float rot = 0f, float roundness = 0.52f)
        {
            for (int i = 0; i < petals; i++)
            {
                float a = (rot + i * 360f / petals) * Mathf.Deg2Rad;
                float px = cx + Mathf.Cos(a) * r * 0.62f;
                float py = cy + Mathf.Sin(a) * r * 0.62f;
                p.Fill(PaintPath.Ellipse(px, py, r * 0.52f, r * roundness * 0.78f, a * Mathf.Rad2Deg),
                    B(petal).Vol(0.45f).Ink(Mathf.Max(0.45f, r * 0.07f)));
            }
            p.Fill(PaintPath.Ellipse(cx, cy, r * 0.3f, r * 0.28f), B(center).Ink(Mathf.Max(0.4f, r * 0.06f)));
            p.Shine(cx - r * 0.09f, cy + r * 0.1f, r * 0.09f, r * 0.07f, 0f, 0.6f);
        }

        /// <summary>Signatur-Motiv: eine pralle Erdbeere mit goldenen Kernen und Kelchblatt.</summary>
        public static void DrawStrawberry(StorybookPainter p, float cx, float cy, float s, Color body, Color seeds, float rot = 0f, bool leaves = true)
        {
            PaintPath berry = new PaintPath()
                .MoveTo(cx, cy - s)
                .CurveTo(cx - s * 0.42f, cy - s * 0.92f, cx - s * 1.02f, cy - s * 0.05f, cx - s * 0.84f, cy + s * 0.48f)
                .CurveTo(cx - s * 0.70f, cy + s * 0.92f, cx - s * 0.25f, cy + s * 0.88f, cx, cy + s * 0.74f)
                .CurveTo(cx + s * 0.25f, cy + s * 0.88f, cx + s * 0.70f, cy + s * 0.92f, cx + s * 0.84f, cy + s * 0.48f)
                .CurveTo(cx + s * 1.02f, cy - s * 0.05f, cx + s * 0.42f, cy - s * 0.92f, cx, cy - s)
                .Transform(0, 0, 1f, rot, cx, cy);
            float ink = Mathf.Clamp(s * 0.075f, 0.55f, 1.7f);
            p.Fill(berry, B(Pal.Light(body, 0.08f), Pal.Dark(body, 0.12f)).Vol(0.8f).Ink(ink));
            float cr = Mathf.Cos(rot * Mathf.Deg2Rad);
            float sr = Mathf.Sin(rot * Mathf.Deg2Rad);
            float[] sx = { -0.5f, -0.02f, 0.46f, -0.26f, 0.22f, -0.56f, 0.6f, -0.02f, -0.22f, 0.2f, 0.0f };
            float[] sy = { 0.34f, 0.38f, 0.32f, 0.08f, 0.06f, -0.02f, 0.0f, -0.2f, -0.44f, -0.42f, -0.7f };
            int count = s < 7f ? 7 : 11;
            for (int i = 0; i < count; i++)
            {
                float x = sx[i] * s;
                float y = sy[i] * s;
                p.Fill(PaintPath.Ellipse(cx + x * cr - y * sr, cy + x * sr + y * cr, s * 0.055f + 0.12f, s * 0.095f + 0.15f, rot + sx[i] * 26f),
                    B(seeds).Vol(0f).Wash(0f).Ink(s > 14f ? s * 0.022f : 0f, Pal.Dark(body, 0.45f)));
            }
            p.PushClip(berry);
            float hx = -0.42f * s, hy = 0.40f * s;
            p.Shine(cx + hx * cr - hy * sr, cy + hx * sr + hy * cr, s * 0.13f, s * 0.22f, rot + 28f, 0.6f);
            p.PopClip();
            if (!leaves) return;
            for (int i = 0; i < 6; i++)
            {
                float a = (rot + 90f + (i - 2.5f) * 44f) * Mathf.Deg2Rad;
                float bx = cx - sr * s * 0.7f;
                float by = cy + cr * s * 0.7f;
                float len = s * (i == 0 || i == 5 ? 0.62f : 0.58f);
                p.Fill(PaintPath.Leaf(bx, by, bx + Mathf.Cos(a) * len, by + Mathf.Sin(a) * len * 0.72f, s * 0.24f, 0f),
                    B(Pal.LeafLight, Pal.Leaf).Ink(ink * 0.75f));
            }
        }

        private static void Sparkle(StorybookPainter p, float x, float y, float r, Color c, float alpha = 0.95f)
        {
            p.Glow(x, y, r * 1.7f, r * 1.7f, c, alpha * 0.55f);
            p.Fill(PaintPath.Star(x, y, r, r * 0.2f, 4), B(Pal.Light(c, 0.7f)).Vol(0f).Wash(0f).NoInk().Fade(alpha));
        }

        private static void GrassTuft(StorybookPainter p, float x, float y, float h, int blades, int seed, Color c)
        {
            var r = new PaintRandom(seed);
            for (int i = 0; i < blades; i++)
            {
                float ox = r.Range(-h * 0.35f, h * 0.35f);
                float lean = ox * 0.9f + r.Range(-h * 0.15f, h * 0.15f);
                float hh = h * r.Range(0.6f, 1.05f);
                p.Taper(PaintPath.Open(x + ox * 0.5f, y, x + ox * 0.6f + lean * 0.35f, y + hh * 0.55f, x + ox + lean, y + hh),
                    h * 0.16f, h * 0.03f, Pal.Mix(c, i % 2 == 0 ? Pal.LeafLight : Pal.LeafDark, r.Range(0.05f, 0.45f)));
            }
        }
    }
}
