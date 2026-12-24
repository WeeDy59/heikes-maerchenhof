using System;
using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Kleiner, schneller und plattformunabhängig deterministischer Zufallsgenerator.</summary>
    public sealed class PaintRandom
    {
        private uint state;

        public PaintRandom(int seed)
        {
            state = (uint)seed * 2654435761u + 0x9E3779B9u;
            if (state == 0) state = 1;
            for (int i = 0; i < 4; i++) Next();
        }

        public uint Next()
        {
            state ^= state << 13;
            state ^= state >> 17;
            state ^= state << 5;
            return state;
        }

        public float Value { get { return (Next() & 0xFFFFFF) / 16777216f; } }
        public float Range(float a, float b) { return a + (b - a) * Value; }
        public int Int(int a, int bExclusive) { return a + (int)(Next() % (uint)Mathf.Max(1, bExclusive - a)); }
    }

    /// <summary>Vektorpfad in logischen Koordinaten (Breite = 100, y zeigt nach oben).</summary>
    public sealed class PaintPath
    {
        public readonly List<List<Vector2>> Contours = new List<List<Vector2>>();
        public bool Closed = true;

        private List<Vector2> current;

        public PaintPath MoveTo(float x, float y)
        {
            current = new List<Vector2> { new Vector2(x, y) };
            Contours.Add(current);
            return this;
        }

        public PaintPath LineTo(float x, float y)
        {
            current.Add(new Vector2(x, y));
            return this;
        }

        public PaintPath QuadTo(float cx, float cy, float x, float y)
        {
            Vector2 a = current[current.Count - 1];
            Vector2 c = new Vector2(cx, cy);
            Vector2 b = new Vector2(x, y);
            const int steps = 14;
            for (int i = 1; i <= steps; i++)
            {
                float t = i / (float)steps;
                float u = 1f - t;
                current.Add(a * (u * u) + c * (2f * u * t) + b * (t * t));
            }
            return this;
        }

        public PaintPath CurveTo(float c1x, float c1y, float c2x, float c2y, float x, float y)
        {
            Vector2 a = current[current.Count - 1];
            Vector2 c1 = new Vector2(c1x, c1y);
            Vector2 c2 = new Vector2(c2x, c2y);
            Vector2 b = new Vector2(x, y);
            const int steps = 18;
            for (int i = 1; i <= steps; i++)
            {
                float t = i / (float)steps;
                float u = 1f - t;
                current.Add(a * (u * u * u) + c1 * (3f * u * u * t) + c2 * (3f * u * t * t) + b * (t * t * t));
            }
            return this;
        }

        public PaintPath Add(PaintPath other)
        {
            Contours.AddRange(other.Contours);
            return this;
        }

        public static PaintPath Ellipse(float cx, float cy, float rx, float ry, float rotDeg = 0f)
        {
            var p = new PaintPath();
            var pts = new List<Vector2>();
            int n = Mathf.Clamp((int)(Mathf.Max(rx, ry) * 2.2f) + 14, 14, 72);
            float cr = Mathf.Cos(rotDeg * Mathf.Deg2Rad);
            float sr = Mathf.Sin(rotDeg * Mathf.Deg2Rad);
            for (int i = 0; i < n; i++)
            {
                float a = i / (float)n * Mathf.PI * 2f;
                float x = Mathf.Cos(a) * rx;
                float y = Mathf.Sin(a) * ry;
                pts.Add(new Vector2(cx + x * cr - y * sr, cy + x * sr + y * cr));
            }
            p.Contours.Add(pts);
            return p;
        }

        public static PaintPath RoundRect(float x, float y, float w, float h, float r)
        {
            r = Mathf.Min(r, Mathf.Min(w, h) * 0.5f);
            var p = new PaintPath();
            var pts = new List<Vector2>();
            const int n = 9;
            Vector2[] centers =
            {
                new Vector2(x + w - r, y + h - r), new Vector2(x + r, y + h - r),
                new Vector2(x + r, y + r), new Vector2(x + w - r, y + r)
            };
            for (int c = 0; c < 4; c++)
            {
                for (int i = 0; i <= n; i++)
                {
                    float a = (c * 90f + i * 90f / n) * Mathf.Deg2Rad;
                    pts.Add(centers[c] + new Vector2(Mathf.Cos(a), Mathf.Sin(a)) * r);
                }
            }
            p.Contours.Add(pts);
            return p;
        }

        public static PaintPath Poly(params float[] xy)
        {
            var p = new PaintPath();
            var pts = new List<Vector2>();
            for (int i = 0; i + 1 < xy.Length; i += 2) pts.Add(new Vector2(xy[i], xy[i + 1]));
            p.Contours.Add(pts);
            return p;
        }

        /// <summary>Weiche geschlossene Kurve durch alle Punkte (Catmull-Rom).</summary>
        public static PaintPath Smooth(params float[] xy)
        {
            var src = new List<Vector2>();
            for (int i = 0; i + 1 < xy.Length; i += 2) src.Add(new Vector2(xy[i], xy[i + 1]));
            return SmoothPoints(src, true);
        }

        /// <summary>Weiche offene Kurve durch alle Punkte (für Konturstriche).</summary>
        public static PaintPath Open(params float[] xy)
        {
            var src = new List<Vector2>();
            for (int i = 0; i + 1 < xy.Length; i += 2) src.Add(new Vector2(xy[i], xy[i + 1]));
            return SmoothPoints(src, false);
        }

        public static PaintPath SmoothPoints(List<Vector2> src, bool closed)
        {
            var p = new PaintPath { Closed = closed };
            var pts = new List<Vector2>();
            int n = src.Count;
            int segments = closed ? n : n - 1;
            const int steps = 9;
            for (int i = 0; i < segments; i++)
            {
                Vector2 p0 = closed ? src[(i - 1 + n) % n] : src[Mathf.Max(0, i - 1)];
                Vector2 p1 = src[i];
                Vector2 p2 = src[(i + 1) % n];
                Vector2 p3 = closed ? src[(i + 2) % n] : src[Mathf.Min(n - 1, i + 2)];
                for (int s = 0; s < steps; s++)
                {
                    float t = s / (float)steps;
                    float t2 = t * t;
                    float t3 = t2 * t;
                    pts.Add(0.5f * ((2f * p1) + (p2 - p0) * t + (2f * p0 - 5f * p1 + 4f * p2 - p3) * t2
                                    + (3f * p1 - p0 - 3f * p2 + p3) * t3));
                }
            }
            if (!closed) pts.Add(src[n - 1]);
            p.Contours.Add(pts);
            return p;
        }

        /// <summary>Unregelmäßiger, handgemalter Klecks.</summary>
        public static PaintPath Blob(float cx, float cy, float rx, float ry, float wobble, int seed, int points = 9)
        {
            var rnd = new PaintRandom(seed);
            var src = new List<Vector2>();
            for (int i = 0; i < points; i++)
            {
                float a = (i + rnd.Range(-0.18f, 0.18f)) / points * Mathf.PI * 2f;
                float k = 1f + rnd.Range(-wobble, wobble);
                src.Add(new Vector2(cx + Mathf.Cos(a) * rx * k, cy + Mathf.Sin(a) * ry * k));
            }
            return SmoothPoints(src, true);
        }

        /// <summary>Wolkige Kontur mit runden Buckeln (Baumkronen, Büsche, Wolken).</summary>
        public static PaintPath Cloud(float cx, float cy, float rx, float ry, int bumps, float depth, int seed)
        {
            var rnd = new PaintRandom(seed);
            var p = new PaintPath();
            var pts = new List<Vector2>();
            float off = rnd.Range(0f, 1f);
            var sizes = new float[bumps];
            for (int i = 0; i < bumps; i++) sizes[i] = rnd.Range(0.75f, 1.25f);
            const int per = 10;
            for (int b = 0; b < bumps; b++)
            {
                for (int i = 0; i < per; i++)
                {
                    float t = i / (float)per;
                    float a = (b + t + off) / bumps * Mathf.PI * 2f;
                    float k = 1f - depth + depth * 1.5f * Mathf.Sqrt(Mathf.Max(0f, Mathf.Sin(t * Mathf.PI))) * sizes[b];
                    pts.Add(new Vector2(cx + Mathf.Cos(a) * rx * k, cy + Mathf.Sin(a) * ry * k));
                }
            }
            p.Contours.Add(pts);
            return p;
        }

        /// <summary>Blattform von der Wurzel zur Spitze; bend biegt das Blatt seitlich.</summary>
        public static PaintPath Leaf(float x0, float y0, float x1, float y1, float width, float bend = 0f)
        {
            var a = new Vector2(x0, y0);
            var b = new Vector2(x1, y1);
            Vector2 d = b - a;
            var n = new Vector2(-d.y, d.x).normalized;
            Vector2 mid = a + d * 0.45f + n * bend;
            var p = new PaintPath();
            Vector2 l = mid + n * width;
            Vector2 r = mid - n * width;
            p.MoveTo(a.x, a.y);
            p.QuadTo(l.x, l.y, b.x, b.y);
            p.QuadTo(r.x, r.y, a.x, a.y);
            return p;
        }

        public static PaintPath Star(float cx, float cy, float rOuter, float rInner, int points, float rotDeg = 90f)
        {
            var p = new PaintPath();
            var pts = new List<Vector2>();
            for (int i = 0; i < points * 2; i++)
            {
                float a = (rotDeg + i * 180f / points) * Mathf.Deg2Rad;
                float r = (i & 1) == 0 ? rOuter : rInner;
                pts.Add(new Vector2(cx + Mathf.Cos(a) * r, cy + Mathf.Sin(a) * r));
            }
            p.Contours.Add(pts);
            return p;
        }

        public static PaintPath Heart(float cx, float cy, float s)
        {
            return new PaintPath()
                .MoveTo(cx, cy - s)
                .CurveTo(cx - s * 0.5f, cy - s * 0.55f, cx - s * 1.15f, cy - s * 0.05f, cx - s * 1.05f, cy + s * 0.42f)
                .CurveTo(cx - s * 0.95f, cy + s * 0.95f, cx - s * 0.2f, cy + s * 0.98f, cx, cy + s * 0.42f)
                .CurveTo(cx + s * 0.2f, cy + s * 0.98f, cx + s * 0.95f, cy + s * 0.95f, cx + s * 1.05f, cy + s * 0.42f)
                .CurveTo(cx + s * 1.15f, cy - s * 0.05f, cx + s * 0.5f, cy - s * 0.55f, cx, cy - s);
        }

        public PaintPath Transform(float dx, float dy, float scale = 1f, float rotDeg = 0f, float pivotX = 0f, float pivotY = 0f)
        {
            var p = new PaintPath { Closed = Closed };
            float cr = Mathf.Cos(rotDeg * Mathf.Deg2Rad) * scale;
            float sr = Mathf.Sin(rotDeg * Mathf.Deg2Rad) * scale;
            foreach (var c in Contours)
            {
                var pts = new List<Vector2>(c.Count);
                foreach (var v in c)
                {
                    float x = v.x - pivotX;
                    float y = v.y - pivotY;
                    pts.Add(new Vector2(x * cr - y * sr + pivotX + dx, x * sr + y * cr + pivotY + dy));
                }
                p.Contours.Add(pts);
            }
            return p;
        }

        public PaintPath MirrorX(float axis)
        {
            var p = new PaintPath { Closed = Closed };
            foreach (var c in Contours)
            {
                var pts = new List<Vector2>(c.Count);
                foreach (var v in c) pts.Add(new Vector2(2f * axis - v.x, v.y));
                p.Contours.Add(pts);
            }
            return p;
        }
    }

    /// <summary>Malstil für eine einzelne Fläche.</summary>
    public sealed class Brush
    {
        public Color Base = Color.white;
        public Color Bottom;
        public bool HasBottom;
        public float Volume = 0.55f;
        public float Water = 1f;
        public float Line = 0.9f;
        public Color LineColor;
        public bool HasLineColor;
        public float Alpha = 1f;
        public float LineAlpha = 0.85f;

        public Brush(Color c) { Base = c; }
        public Brush(Color top, Color bottom) { Base = top; Bottom = bottom; HasBottom = true; }
        public Brush Vol(float v) { Volume = v; return this; }
        public Brush Wash(float w) { Water = w; return this; }
        public Brush Ink(float w) { Line = w; return this; }
        public Brush Ink(float w, Color c) { Line = w; LineColor = c; HasLineColor = true; return this; }
        public Brush Fade(float a) { Alpha = a; return this; }
        public Brush NoInk() { Line = 0f; return this; }
    }

    /// <summary>
    /// Mehrschichtiger Aquarellmaler: weiche Volumenlichter, Pigmentränder, Papierkorn und
    /// leicht zittrige Tuschekonturen. Läuft vollständig auf der CPU (auch ohne Grafikkarte im CI-Build).
    /// </summary>
    public sealed class StorybookPainter
    {
        public readonly int W;
        public readonly int H;
        public readonly float Scale;
        public readonly float LogicalHeight;
        public float InkScale = 1f;

        private readonly float[] pr;
        private readonly float[] pg;
        private readonly float[] pb;
        private readonly float[] pa;
        private readonly int seed;
        private int shapeCounter;
        private float[] clip;
        private readonly Stack<float[]> clipStack = new Stack<float[]>();

        public StorybookPainter(int width, int height, int seed)
        {
            W = width;
            H = height;
            this.seed = seed;
            Scale = width / 100f;
            LogicalHeight = height / Scale;
            int n = width * height;
            pr = new float[n];
            pg = new float[n];
            pb = new float[n];
            pa = new float[n];
        }

        // ------------------------------------------------------------------ Rauschen

        private static float Hash(int x, int y, int s)
        {
            unchecked
            {
                uint h = (uint)(x * 374761393 + y * 668265263 + s * 1274126177);
                h = (h ^ (h >> 13)) * 1274126177u;
                h ^= h >> 16;
                return (h & 0xFFFFFF) / 16777216f;
            }
        }

        public static float Noise(float x, float y, int s)
        {
            int xi = Mathf.FloorToInt(x);
            int yi = Mathf.FloorToInt(y);
            float fx = x - xi;
            float fy = y - yi;
            fx = fx * fx * (3f - 2f * fx);
            fy = fy * fy * (3f - 2f * fy);
            float a = Hash(xi, yi, s);
            float b = Hash(xi + 1, yi, s);
            float c = Hash(xi, yi + 1, s);
            float d = Hash(xi + 1, yi + 1, s);
            return a + (b - a) * fx + (c - a) * fy + (a - b - c + d) * fx * fy;
        }

        public static float Fbm(float x, float y, int s)
        {
            return Noise(x, y, s) * 0.55f + Noise(x * 2.1f + 7.3f, y * 2.1f + 1.7f, s + 11) * 0.3f
                   + Noise(x * 4.3f + 2.9f, y * 4.3f + 9.1f, s + 23) * 0.15f;
        }

        // ------------------------------------------------------------------ Rasterung

        private struct Box
        {
            public int X0, Y0, X1, Y1;
            public int Width { get { return X1 - X0; } }
            public int Height { get { return Y1 - Y0; } }
            public bool Empty { get { return X1 <= X0 || Y1 <= Y0; } }
        }

        private Box Bounds(PaintPath path, float padPixels)
        {
            float minX = float.MaxValue, minY = float.MaxValue, maxX = float.MinValue, maxY = float.MinValue;
            foreach (var c in path.Contours)
            {
                foreach (var v in c)
                {
                    if (v.x < minX) minX = v.x;
                    if (v.x > maxX) maxX = v.x;
                    if (v.y < minY) minY = v.y;
                    if (v.y > maxY) maxY = v.y;
                }
            }
            Box b;
            b.X0 = Mathf.Clamp(Mathf.FloorToInt(minX * Scale - padPixels), 0, W);
            b.Y0 = Mathf.Clamp(Mathf.FloorToInt(minY * Scale - padPixels), 0, H);
            b.X1 = Mathf.Clamp(Mathf.CeilToInt(maxX * Scale + padPixels), 0, W);
            b.Y1 = Mathf.Clamp(Mathf.CeilToInt(maxY * Scale + padPixels), 0, H);
            return b;
        }

        private float[] Coverage(PaintPath path, Box b)
        {
            const int sub = 5;
            var mask = new float[b.Width * b.Height];
            var xs = new List<float>(16);
            var ws = new List<int>(16);
            for (int y = b.Y0; y < b.Y1; y++)
            {
                int row = (y - b.Y0) * b.Width;
                for (int s = 0; s < sub; s++)
                {
                    float sy = (y + (s + 0.5f) / sub) / Scale;
                    xs.Clear();
                    ws.Clear();
                    foreach (var c in path.Contours)
                    {
                        int n = c.Count;
                        for (int i = 0; i < n; i++)
                        {
                            Vector2 p = c[i];
                            Vector2 q = c[i + 1 == n ? 0 : i + 1];
                            if ((p.y <= sy) == (q.y <= sy)) continue;
                            float x = (p.x + (sy - p.y) / (q.y - p.y) * (q.x - p.x)) * Scale;
                            int w = p.y <= sy ? 1 : -1;
                            int k = xs.Count;
                            xs.Add(x);
                            ws.Add(w);
                            while (k > 0 && xs[k - 1] > x)
                            {
                                xs[k] = xs[k - 1];
                                ws[k] = ws[k - 1];
                                k--;
                            }
                            xs[k] = x;
                            ws[k] = w;
                        }
                    }
                    int wind = 0;
                    for (int i = 0; i + 1 < xs.Count; i++)
                    {
                        wind += ws[i];
                        if (wind == 0) continue;
                        AddSpan(mask, row, b, xs[i], xs[i + 1], 1f / sub);
                    }
                }
            }
            for (int i = 0; i < mask.Length; i++) if (mask[i] > 1f) mask[i] = 1f;
            return mask;
        }

        private static void AddSpan(float[] mask, int row, Box b, float xa, float xb, float weight)
        {
            float a = Mathf.Max(xa, b.X0);
            float e = Mathf.Min(xb, b.X1);
            if (e <= a) return;
            int ia = (int)a;
            int ie = (int)e;
            if (ia == ie)
            {
                mask[row + ia - b.X0] += (e - a) * weight;
                return;
            }
            mask[row + ia - b.X0] += (ia + 1 - a) * weight;
            for (int x = ia + 1; x < ie; x++) mask[row + x - b.X0] += weight;
            if (ie < b.X1) mask[row + ie - b.X0] += (e - ie) * weight;
        }

        private static float[] Blur(float[] src, int w, int h, int r)
        {
            if (r < 1) return (float[])src.Clone();
            var a = src;
            for (int pass = 0; pass < 2; pass++)
            {
                var t = new float[a.Length];
                float inv = 1f / (2 * r + 1);
                for (int y = 0; y < h; y++)
                {
                    int row = y * w;
                    float sum = 0f;
                    for (int x = -r; x < w; x++)
                    {
                        if (x + r < w) sum += a[row + x + r];
                        if (x - r - 1 >= 0) sum -= a[row + x - r - 1];
                        if (x >= 0) t[row + x] = sum * inv;
                    }
                }
                var o = new float[a.Length];
                for (int x = 0; x < w; x++)
                {
                    float sum = 0f;
                    for (int y = -r; y < h; y++)
                    {
                        if (y + r < h) sum += t[(y + r) * w + x];
                        if (y - r - 1 >= 0) sum -= t[(y - r - 1) * w + x];
                        if (y >= 0) o[y * w + x] = sum * inv;
                    }
                }
                a = o;
            }
            return a;
        }

        private void Blend(int idx, float r, float g, float b, float a)
        {
            if (clip != null) a *= clip[idx];
            if (a <= 0.0005f) return;
            if (a > 1f) a = 1f;
            float k = 1f - a;
            pr[idx] = pr[idx] * k + r * a;
            pg[idx] = pg[idx] * k + g * a;
            pb[idx] = pb[idx] * k + b * a;
            pa[idx] = pa[idx] * k + a;
        }

        // ------------------------------------------------------------------ Beschneidung

        /// <summary>Alles Folgende wird nur innerhalb des Pfads gemalt.</summary>
        public void PushClip(PaintPath path)
        {
            clipStack.Push(clip);
            Box b = Bounds(path, 1f);
            var next = new float[W * H];
            if (!b.Empty)
            {
                float[] m = Coverage(path, b);
                for (int y = b.Y0; y < b.Y1; y++)
                {
                    for (int x = b.X0; x < b.X1; x++)
                    {
                        int i = y * W + x;
                        float v = m[(y - b.Y0) * b.Width + x - b.X0];
                        next[i] = clip == null ? v : v * clip[i];
                    }
                }
            }
            clip = next;
        }

        public void PopClip() { clip = clipStack.Pop(); }

        // ------------------------------------------------------------------ Malen

        public void Fill(PaintPath path, Brush s)
        {
            shapeCounter++;
            int ns = seed * 31 + shapeCounter * 17;
            Box shape = Bounds(path, 0f);
            float size = Mathf.Min(shape.Width, shape.Height);
            int r = Mathf.Clamp((int)(size * 0.13f), 1, 46);
            Box b = Bounds(path, r * 2f + 3f);
            if (b.Empty) return;
            float[] m = Coverage(path, b);
            int w = b.Width;
            int h = b.Height;
            float[] soft = s.Volume > 0f || s.Water > 0f ? Blur(m, w, h, r) : m;
            float hInv = 1f / Mathf.Max(1f, shape.Height);
            float nf = 9f / Mathf.Max(40f, W * 0.35f);
            int off = Mathf.Max(1, (int)(r * 0.8f));
            for (int y = 0; y < h; y++)
            {
                float ty = Mathf.Clamp01((y + b.Y0 - shape.Y0) * hInv);
                Color c0 = s.HasBottom ? Color.Lerp(s.Bottom, s.Base, ty) : s.Base;
                for (int x = 0; x < w; x++)
                {
                    int i = y * w + x;
                    float cov = m[i];
                    if (cov <= 0.002f) continue;
                    float cr = c0.r, cg = c0.g, cb = c0.b;
                    if (s.Volume > 0f)
                    {
                        // Licht von links oben: Differenz der weichgezeichneten Maske.
                        int xl = Mathf.Max(0, x - off), xr = Mathf.Min(w - 1, x + off);
                        int yu = Mathf.Min(h - 1, y + off), yd = Mathf.Max(0, y - off);
                        float l = soft[yd * w + xr] - soft[yu * w + xl];
                        l = Mathf.Clamp(l * 1.15f, -0.7f, 0.75f) * s.Volume;
                        if (l > 0f)
                        {
                            cr += (1f - cr) * l * 0.62f + 0.05f * l;
                            cg += (0.97f - cg) * l * 0.55f;
                            cb += (0.82f - cb) * l * 0.42f;
                        }
                        else
                        {
                            float d = -l;
                            cr *= 1f - d * 0.52f;
                            cg *= 1f - d * 0.62f;
                            cb *= 1f - d * 0.46f;
                        }
                    }
                    if (s.Water > 0f)
                    {
                        float gx = (x + b.X0) * nf;
                        float gy = (y + b.Y0) * nf;
                        float n1 = Fbm(gx, gy, ns) - 0.5f;
                        float n2 = Fbm(gx * 2.7f + 31f, gy * 2.7f, ns + 5) - 0.5f;
                        float v = 1f + (n1 * 0.30f + n2 * 0.12f) * s.Water;
                        cr *= v;
                        cg *= v * (1f + n2 * 0.05f * s.Water);
                        cb *= v * (1f - n1 * 0.10f * s.Water);
                        // Pigment sammelt sich am Rand der Farbfläche.
                        float edge = Mathf.Clamp01(1f - soft[i]) * 0.26f * s.Water;
                        cr *= 1f - edge * 0.75f;
                        cg *= 1f - edge;
                        cb *= 1f - edge * 0.85f;
                    }
                    Blend((y + b.Y0) * W + x + b.X0, Mathf.Clamp01(cr), Mathf.Clamp01(cg), Mathf.Clamp01(cb), cov * s.Alpha);
                }
            }
            if (s.Line > 0f)
            {
                Color lc = s.HasLineColor ? s.LineColor : InkFor(s.HasBottom ? Color.Lerp(s.Base, s.Bottom, 0.5f) : s.Base);
                StrokePath(path, s.Line, s.Line, lc, s.LineAlpha * s.Alpha, true);
            }
        }

        /// <summary>Warme, farbige Tusche passend zur Fläche (nie hartes Schwarz).</summary>
        public static Color InkFor(Color c)
        {
            return new Color(c.r * 0.34f + 0.10f, c.g * 0.24f + 0.055f, c.b * 0.24f + 0.05f, 1f);
        }

        public void Stroke(PaintPath path, float width, Color c, float alpha = 1f)
        {
            StrokePath(path, width, width, c, alpha, false);
        }

        /// <summary>Strich, der von w0 nach w1 ausläuft (Grashalme, Stiele, Haarsträhnen).</summary>
        public void Taper(PaintPath path, float w0, float w1, Color c, float alpha = 1f)
        {
            StrokePath(path, w0, w1, c, alpha, false);
        }

        private void StrokePath(PaintPath path, float w0, float w1, Color c, float alpha, bool wobble)
        {
            float px = Scale * InkScale;
            float maxW = Mathf.Max(w0, w1) * px * 0.5f * 1.3f + 1.5f;
            Box b = Bounds(path, maxW + 1f);
            if (b.Empty) return;
            int w = b.Width;
            var cov = new float[w * b.Height];
            foreach (var pts in path.Contours)
            {
                int n = pts.Count;
                if (n < 2) continue;
                int segs = path.Closed ? n : n - 1;
                float total = 0f;
                for (int i = 0; i < segs; i++) total += (pts[(i + 1) % n] - pts[i]).magnitude;
                float run = 0f;
                for (int i = 0; i < segs; i++)
                {
                    Vector2 p = pts[i] * Scale;
                    Vector2 q = pts[(i + 1) % n] * Scale;
                    Vector2 d = q - p;
                    float len = d.magnitude;
                    float t0 = total > 0f ? run / total : 0f;
                    run += len / Scale;
                    float t1 = total > 0f ? run / total : 1f;
                    float l2 = Mathf.Max(1e-6f, d.x * d.x + d.y * d.y);
                    int x0 = Mathf.Max(b.X0, (int)(Mathf.Min(p.x, q.x) - maxW));
                    int x1 = Mathf.Min(b.X1, (int)(Mathf.Max(p.x, q.x) + maxW) + 2);
                    int y0 = Mathf.Max(b.Y0, (int)(Mathf.Min(p.y, q.y) - maxW));
                    int y1 = Mathf.Min(b.Y1, (int)(Mathf.Max(p.y, q.y) + maxW) + 2);
                    for (int y = y0; y < y1; y++)
                    {
                        for (int x = x0; x < x1; x++)
                        {
                            float dx = x + 0.5f - p.x;
                            float dy = y + 0.5f - p.y;
                            float t = Mathf.Clamp01((dx * d.x + dy * d.y) / l2);
                            float ex = dx - t * d.x;
                            float ey = dy - t * d.y;
                            float dist = Mathf.Sqrt(ex * ex + ey * ey);
                            float tt = t0 + (t1 - t0) * t;
                            float half = (w0 + (w1 - w0) * tt) * px * 0.5f;
                            if (wobble) half *= 0.72f + 0.55f * Noise((x + 3f) * 0.045f, (y + 5f) * 0.045f, seed + 77);
                            float v = half - dist + 0.5f;
                            if (half < 0.5f) v = Mathf.Min(v, half * 2f);
                            if (v <= 0f) continue;
                            if (v > 1f) v = 1f;
                            int k = (y - b.Y0) * w + x - b.X0;
                            if (v > cov[k]) cov[k] = v;
                        }
                    }
                }
            }
            for (int y = 0; y < b.Height; y++)
            {
                for (int x = 0; x < w; x++)
                {
                    float v = cov[y * w + x];
                    if (v <= 0f) continue;
                    float a = v * alpha;
                    if (wobble) a *= 0.80f + 0.20f * Noise((x + b.X0) * 0.11f, (y + b.Y0) * 0.11f, seed + 5);
                    Blend((y + b.Y0) * W + x + b.X0, c.r, c.g, c.b, a);
                }
            }
        }

        /// <summary>Weicher Lichtschein bzw. Farbtupfer ohne Kontur.</summary>
        public void Glow(float cx, float cy, float rx, float ry, Color c, float alpha, float power = 1.6f)
        {
            int x0 = Mathf.Clamp((int)((cx - rx) * Scale), 0, W);
            int x1 = Mathf.Clamp((int)((cx + rx) * Scale) + 1, 0, W);
            int y0 = Mathf.Clamp((int)((cy - ry) * Scale), 0, H);
            int y1 = Mathf.Clamp((int)((cy + ry) * Scale) + 1, 0, H);
            for (int y = y0; y < y1; y++)
            {
                for (int x = x0; x < x1; x++)
                {
                    float dx = ((x + 0.5f) / Scale - cx) / rx;
                    float dy = ((y + 0.5f) / Scale - cy) / ry;
                    float d = 1f - Mathf.Sqrt(dx * dx + dy * dy);
                    if (d <= 0f) continue;
                    Blend(y * W + x, c.r, c.g, c.b, Mathf.Pow(d, power) * alpha);
                }
            }
        }

        /// <summary>Weicher Bodenschatten, der Objekte auf der Wiese verankert.</summary>
        public void GroundShadow(float cx, float cy, float rx, float ry, float alpha = 0.34f)
        {
            Glow(cx, cy, rx, ry, new Color(0.13f, 0.16f, 0.10f), alpha * 1.5f, 0.75f);
        }

        /// <summary>Kurzes helles Glanzlicht.</summary>
        public void Shine(float cx, float cy, float rx, float ry, float rot = 0f, float alpha = 0.7f)
        {
            Fill(PaintPath.Ellipse(cx, cy, rx, ry, rot), new Brush(new Color(1f, 0.99f, 0.93f)).Vol(0f).Wash(0f).NoInk().Fade(alpha));
        }

        /// <summary>Setzt den gesamten Untergrund mit einem Verlauf und Aquarellwolken.</summary>
        public void Wash(Color top, Color bottom, float strength, float frequency)
        {
            for (int y = 0; y < H; y++)
            {
                Color c = Color.Lerp(bottom, top, y / (float)H);
                for (int x = 0; x < W; x++)
                {
                    float n = Fbm(x / (float)W * frequency, y / (float)W * frequency, seed + 3) - 0.5f;
                    float n2 = Fbm(x / (float)W * frequency * 5f, y / (float)W * frequency * 5f, seed + 8) - 0.5f;
                    float v = 1f + (n * 0.9f + n2 * 0.35f) * strength;
                    Blend(y * W + x, Mathf.Clamp01(c.r * v), Mathf.Clamp01(c.g * v), Mathf.Clamp01(c.b * (v - n * 0.3f * strength)), 1f);
                }
            }
        }

        /// <summary>Weicher Schlagschatten hinter allem bisher Gemalten (für UI-Rahmen und Icons).</summary>
        public void DropShadow(float dx, float dy, float blur, float alpha)
        {
            float[] s = Blur(pa, W, H, Mathf.Max(1, (int)(blur * Scale)));
            int ox = (int)(dx * Scale);
            int oy = (int)(dy * Scale);
            for (int y = 0; y < H; y++)
            {
                for (int x = 0; x < W; x++)
                {
                    int sx = x - ox;
                    int sy = y - oy;
                    if (sx < 0 || sy < 0 || sx >= W || sy >= H) continue;
                    int i = y * W + x;
                    float a = s[sy * W + sx] * alpha * (1f - pa[i]);
                    if (a <= 0f) continue;
                    pr[i] += 0.17f * a;
                    pg[i] += 0.11f * a;
                    pb[i] += 0.07f * a;
                    pa[i] += a;
                }
            }
        }

        /// <summary>Dünner cremefarbener Papierrand wie bei ausgeschnittenen Bilderbuchfiguren.</summary>
        public void PaperRim(float width, Color c, float alpha)
        {
            int r = Mathf.Max(1, (int)(width * Scale));
            var hard = new float[W * H];
            for (int i = 0; i < hard.Length; i++) hard[i] = pa[i] > 0.4f ? 1f : 0f;
            float[] s = Blur(hard, W, H, r);
            for (int i = 0; i < s.Length; i++)
            {
                float a = Mathf.Clamp01(s[i] * 5f) * alpha * (1f - pa[i]);
                if (a <= 0f) continue;
                pr[i] += c.r * a;
                pg[i] += c.g * a;
                pb[i] += c.b * a;
                pa[i] += a;
            }
        }

        /// <summary>Papierkörnung auftragen und Farbwerte für die Textur ausgeben (Zeile 0 = unten).</summary>
        public Color32[] Finish(float grain = 1f)
        {
            var res = new Color32[W * H];
            for (int y = 0; y < H; y++)
            {
                for (int x = 0; x < W; x++)
                {
                    int i = y * W + x;
                    float a = pa[i];
                    if (a <= 0.002f)
                    {
                        res[i] = new Color32(255, 250, 238, 0);
                        continue;
                    }
                    float inv = 1f / a;
                    float r = pr[i] * inv;
                    float g = pg[i] * inv;
                    float b = pb[i] * inv;
                    // Leuchtende Bilderbuchfarben: etwas mehr Sättigung und sanft aufgehellt.
                    float lum = r * 0.3f + g * 0.59f + b * 0.11f;
                    r = Mathf.Clamp01((lum + (r - lum) * 1.12f) * 1.05f + 0.008f);
                    g = Mathf.Clamp01((lum + (g - lum) * 1.12f) * 1.05f + 0.006f);
                    b = Mathf.Clamp01((lum + (b - lum) * 1.12f) * 1.04f + 0.002f);
                    if (grain > 0f)
                    {
                        float fine = Hash(x, y, 991) - 0.5f;
                        float fibre = Noise(x * 0.42f, y * 0.16f, 37) - 0.5f;
                        float tooth = Noise(x * 0.21f, y * 0.23f, 53) - 0.5f;
                        float v = 1f + (fine * 0.035f + fibre * 0.045f + tooth * 0.05f) * grain;
                        r *= v;
                        g *= v;
                        b *= v;
                    }
                    res[i] = new Color32(ToByte(r), ToByte(g), ToByte(b), ToByte(a));
                }
            }
            return res;
        }

        private static byte ToByte(float v)
        {
            return (byte)Mathf.Clamp((int)(v * 255f + 0.5f), 0, 255);
        }
    }
}
