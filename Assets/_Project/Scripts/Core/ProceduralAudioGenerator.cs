using System;
using System.Collections.Generic;

namespace HeikesMaerchenhof
{
    /// <summary>
    /// Erzeugt Harfenmusik, Naturklänge und alle Geräusche rein rechnerisch, solange keine eigenen Dateien vorhanden sind.
    /// Bewusst ohne Unity-Funktionen, damit im Hintergrund gerechnet werden kann.
    /// </summary>
    public static class ProceduralAudioGenerator
    {
        public const int Rate = 22050;

        private static float Note(int midi) { return (float)(440.0 * Math.Pow(2.0, (midi - 69) / 12.0)); }

        /// <summary>Gezupfte Harfensaite mit weichen Obertönen.</summary>
        private static void Pluck(float[] b, float at, float freq, float vol, float decay, bool wrap = true)
        {
            int start = (int)(at * Rate);
            int len = (int)(decay * 3.2f * Rate);
            for (int i = 0; i < len; i++)
            {
                int k = start + i;
                if (k >= b.Length) { if (!wrap) return; k %= b.Length; }
                float t = i / (float)Rate;
                float env = (float)Math.Exp(-t / decay) * Math.Min(1f, i / 60f);
                double p = 2.0 * Math.PI * freq * t;
                b[k] += (float)(Math.Sin(p) + 0.42 * Math.Sin(2 * p) * Math.Exp(-t * 3) + 0.18 * Math.Sin(3 * p) * Math.Exp(-t * 5) + 0.07 * Math.Sin(5 * p) * Math.Exp(-t * 9)) * env * vol;
            }
        }

        private static void Pad(float[] b, float at, float length, float freq, float vol)
        {
            int start = (int)(at * Rate);
            int len = (int)(length * Rate);
            for (int i = 0; i < len; i++)
            {
                float t = i / (float)Rate;
                float env = (float)Math.Sin(Math.PI * i / len);
                b[(start + i) % b.Length] += (float)(Math.Sin(2 * Math.PI * freq * t) + 0.5 * Math.Sin(2 * Math.PI * freq * 1.003 * t)) * env * vol;
            }
        }

        /// <summary>Nahtlos wiederholbare Melodie in Dur-Pentatonik. Menü: ruhig, Hof: etwas beschwingter.</summary>
        public static float[] Music(bool menu)
        {
            float beat = menu ? 0.46f : 0.36f;
            int bars = 16;
            var b = new float[(int)(bars * 8 * beat * Rate)];
            int[] roots = menu ? new[] { 53, 58, 50, 60, 53, 57, 58, 60 } : new[] { 55, 52, 48, 50, 55, 59, 48, 50 };
            bool[] minor = menu ? new[] { false, false, true, false, false, true, false, false } : new[] { false, true, false, false, false, true, false, false };
            int[] scale = { 0, 2, 4, 7, 9, 12, 14, 16, 19, 21 };
            int key = menu ? 65 : 67;
            var r = new Random(menu ? 11 : 23);
            int step = 4;
            int[] motif = new int[8];
            for (int i = 0; i < 8; i++) { step = Math.Max(0, Math.Min(8, step + r.Next(-2, 3))); motif[i] = step; }
            for (int bar = 0; bar < bars; bar++)
            {
                int root = roots[bar % 8];
                int third = minor[bar % 8] ? 3 : 4;
                int[] arp = { 0, 7, 12, 12 + third, 19, 12 + third, 12, 7 };
                for (int s = 0; s < 8; s++)
                {
                    float t = (bar * 8 + s) * beat;
                    Pluck(b, t, Note(root + arp[s]), 0.13f, 0.75f);
                    bool melody = bar % 4 != 3 ? s % 2 == 0 || s == 5 : s == 0 || s == 4;
                    if (!melody || bar < 2) continue;
                    int m = motif[(s + bar * 3) % 8];
                    if (bar >= 8) m = Math.Min(9, m + 1);
                    if (s == 0 && bar % 4 == 0) m = 5;
                    Pluck(b, t + (float)r.NextDouble() * 0.012f, Note(key + scale[m]), s == 0 ? 0.24f : 0.18f, 0.95f);
                }
                Pad(b, bar * 8 * beat, 8 * beat * 1.15f, Note(root), 0.035f);
                Pad(b, bar * 8 * beat, 8 * beat * 1.15f, Note(root + 12 + third), 0.020f);
                Pad(b, bar * 8 * beat, 8 * beat * 1.15f, Note(root + 19), 0.020f);
            }
            Echo(b, 0.29f, 0.30f);
            return Normalize(b, 0.62f);
        }

        private static void Echo(float[] b, float seconds, float amount)
        {
            int d = (int)(seconds * Rate);
            var src = (float[])b.Clone();
            for (int i = 0; i < b.Length; i++)
                b[i] += src[(i - d + b.Length) % b.Length] * amount + src[(i - 2 * d + b.Length) % b.Length] * amount * amount;
        }

        private static float[] Normalize(float[] b, float peak)
        {
            float m = 0.0001f;
            foreach (float v in b) m = Math.Max(m, Math.Abs(v));
            for (int i = 0; i < b.Length; i++) b[i] = b[i] / m * peak;
            return b;
        }

        /// <summary>Naturteppich: Tag mit Vogelstimmen, Nacht mit Grillen, dazu leiser Wind; Regen als Rauschen.</summary>
        public static float[] Nature(string kind)
        {
            var b = new float[Rate * 16];
            var r = new Random(kind.Length * 17);
            float low = 0f, low2 = 0f;
            for (int i = 0; i < b.Length; i++)
            {
                float n = (float)r.NextDouble() * 2f - 1f;
                low += (n - low) * (kind == "regen" ? 0.35f : 0.02f);
                low2 += (low - low2) * 0.1f;
                float edge = Math.Min(1f, Math.Min(i, b.Length - i) / (Rate * 0.5f));
                b[i] = (kind == "regen" ? low * 0.30f : low2 * (0.5f + 0.4f * (float)Math.Sin(2 * Math.PI * i / b.Length * 3))) * (0.4f + 0.6f * edge);
            }
            if (kind == "tag")
                for (int k = 0; k < 16; k++) Chirp(b, (float)r.NextDouble() * 14.5f, 2300f + r.Next(1900), 2 + r.Next(4), 0.05f + (float)r.NextDouble() * 0.06f, r);
            if (kind == "nacht")
                for (float t = 0.3f; t < 15f; t += 0.9f + (float)r.NextDouble() * 0.5f)
                    for (int j = 0; j < 3; j++) Tone(b, t + j * 0.07f, 0.05f, 4100f, 4100f, 0.05f);
            return Normalize(b, 0.4f);
        }

        private static void Chirp(float[] b, float at, float f, int n, float vol, Random r)
        {
            for (int i = 0; i < n; i++) Tone(b, at + i * 0.13f, 0.09f, f + r.Next(-300, 300), f * (r.Next(2) == 0 ? 1.25f : 0.8f), vol);
        }

        private static void Tone(float[] b, float at, float len, float f0, float f1, float vol, float harmonics = 0f)
        {
            int s = (int)(at * Rate);
            int n = (int)(len * Rate);
            double phase = 0;
            for (int i = 0; i < n && s + i < b.Length; i++)
            {
                float t = i / (float)n;
                phase += 2 * Math.PI * (f0 + (f1 - f0) * t) / Rate;
                float env = (float)Math.Sin(Math.PI * t);
                b[s + i] += (float)(Math.Sin(phase) + harmonics * Math.Sin(2 * phase) + harmonics * 0.6 * Math.Sin(3 * phase) + harmonics * 0.4 * Math.Sin(5 * phase)) * env * vol;
            }
        }

        private static void Noise(float[] b, float at, float len, float vol, float bright, int seed)
        {
            var r = new Random(seed);
            int s = (int)(at * Rate);
            int n = (int)(len * Rate);
            float low = 0f;
            for (int i = 0; i < n && s + i < b.Length; i++)
            {
                low += ((float)r.NextDouble() * 2f - 1f - low) * bright;
                b[s + i] += low * vol * (float)Math.Sin(Math.PI * i / n);
            }
        }

        private static float[] New(float seconds) { return new float[(int)(seconds * Rate)]; }

        /// <summary>Alle Geräusche nach Namen; Tierlaute heißen „tier_huhn“, „tier_kuh“ usw.</summary>
        public static float[] Sound(string name)
        {
            float[] b;
            switch (name)
            {
                case "plopp": b = New(0.22f); Tone(b, 0f, 0.09f, 320f, 760f, 1f); Tone(b, 0.07f, 0.12f, 900f, 1250f, 0.35f); break;
                case "wasser": b = New(0.6f); for (int i = 0; i < 9; i++) Tone(b, i * 0.055f, 0.06f, 700f + i * 97 % 500, 1300f + i * 131 % 700, 0.5f); Noise(b, 0f, 0.55f, 0.8f, 0.3f, 3); break;
                case "saat": b = New(0.35f); for (int i = 0; i < 6; i++) Noise(b, i * 0.05f, 0.05f, 1f, 0.6f, i + 5); break;
                case "tipp": b = New(0.09f); Tone(b, 0f, 0.08f, 620f, 520f, 0.8f, 0.2f); break;
                case "auf": b = New(0.3f); Tone(b, 0f, 0.12f, 420f, 640f, 0.6f); Tone(b, 0.09f, 0.18f, 640f, 860f, 0.5f); break;
                case "zu": b = New(0.22f); Tone(b, 0f, 0.2f, 640f, 380f, 0.6f); break;
                case "taler": b = New(0.5f); Pluck(b, 0f, 1568f, 0.7f, 0.10f, false); Pluck(b, 0.07f, 2093f, 0.7f, 0.14f, false); break;
                case "glitzer": b = New(0.9f); for (int i = 0; i < 7; i++) Pluck(b, i * 0.06f, Note(84 + new[] { 0, 4, 7, 9, 12, 16, 19 }[i]), 0.4f, 0.14f, false); break;
                case "bauen": b = New(0.45f); for (int i = 0; i < 3; i++) { Tone(b, i * 0.13f, 0.05f, 240f, 150f, 1f, 0.5f); Noise(b, i * 0.13f, 0.04f, 0.7f, 0.5f, i + 1); } break;
                case "level": b = New(2.2f); { int[] n = { 72, 76, 79, 84, 88, 91, 96 }; for (int i = 0; i < n.Length; i++) { Pluck(b, i * 0.11f, Note(n[i]), 0.5f, 0.45f, false); Pluck(b, i * 0.11f, Note(n[i] - 12), 0.3f, 0.5f, false); } } break;
                case "quest": b = New(1.3f); { int[] n = { 67, 72, 76, 79 }; for (int i = 0; i < 4; i++) Pluck(b, i * 0.12f, Note(n[i] + 12), 0.5f, 0.35f, false); } break;
                case "seite": b = New(0.3f); Noise(b, 0f, 0.28f, 1f, 0.25f, 9); break;
                case "piep": b = New(0.45f); Tone(b, 0f, 0.09f, 2400f, 3100f, 0.6f); Tone(b, 0.11f, 0.09f, 3000f, 2500f, 0.6f); Tone(b, 0.24f, 0.14f, 2500f, 3500f, 0.6f); break;
                case "text": b = New(0.04f); Tone(b, 0f, 0.035f, 760f, 700f, 0.35f); break;
                case "tier_huhn": b = New(0.6f); for (int i = 0; i < 3; i++) Tone(b, i * 0.13f, 0.08f, 620f, 480f, 0.6f, 0.6f); Tone(b, 0.4f, 0.18f, 560f, 880f, 0.7f, 0.6f); break;
                case "tier_kuh": b = New(1.2f); Tone(b, 0f, 1.1f, 150f, 118f, 0.7f, 0.9f); break;
                case "tier_ente": b = New(0.55f); for (int i = 0; i < 3; i++) Tone(b, i * 0.17f, 0.12f, 430f, 330f, 0.6f, 1.1f); break;
                case "tier_ziege": case "tier_schaf": b = New(0.8f); { float f = name == "tier_ziege" ? 480f : 330f; for (int i = 0; i < 9; i++) Tone(b, i * 0.075f, 0.085f, f + (i % 2) * 30f, f, 0.6f, 0.9f); } break;
                case "tier_schwein": b = New(0.5f); for (int i = 0; i < 2; i++) { Noise(b, i * 0.2f, 0.16f, 1f, 0.12f, i + 2); Tone(b, i * 0.2f, 0.16f, 120f, 170f, 0.5f, 1f); } break;
                case "tier_eule": b = New(1.1f); Tone(b, 0f, 0.3f, 380f, 350f, 0.7f); Tone(b, 0.42f, 0.6f, 390f, 320f, 0.7f); break;
                case "tier_pony": case "tier_einhorn": b = New(0.9f); for (int i = 0; i < 8; i++) Tone(b, i * 0.1f, 0.11f, 900f - i * 65f, 820f - i * 65f, 0.5f, 0.7f); if (name == "tier_einhorn") for (int i = 0; i < 4; i++) Pluck(b, i * 0.09f, Note(88 + i * 3), 0.4f, 0.1f, false); break;
                case "tier_biene": b = New(0.8f); Tone(b, 0f, 0.8f, 210f, 235f, 0.5f, 0.8f); break;
                case "tier_hund": b = New(0.6f); for (int i = 0; i < 2; i++) { Tone(b, i * 0.24f, 0.15f, 420f, 250f, 0.8f, 0.9f); Noise(b, i * 0.24f, 0.09f, 0.5f, 0.3f, i + 4); } break;
                case "tier_katze": b = New(0.9f); Tone(b, 0f, 0.35f, 520f, 780f, 0.6f, 0.5f); Tone(b, 0.3f, 0.55f, 780f, 470f, 0.6f, 0.5f); break;
                case "platsch": b = New(0.55f); Tone(b, 0f, 0.10f, 520f, 190f, 0.9f); Noise(b, 0.02f, 0.45f, 1.1f, 0.35f, 6); for (int i = 0; i < 5; i++) Tone(b, 0.12f + i * 0.06f, 0.06f, 800f + i * 137 % 500, 1300f, 0.3f); break;
                case "rakete": b = New(0.8f); Tone(b, 0f, 0.7f, 500f, 1700f, 0.22f); Noise(b, 0f, 0.7f, 0.25f, 0.5f, 11); break;
                case "feuerwerk": b = New(1.4f); Tone(b, 0f, 0.28f, 110f, 46f, 0.9f, 0.3f); Noise(b, 0f, 0.35f, 0.8f, 0.12f, 12); for (int i = 0; i < 14; i++) Noise(b, 0.25f + i * 0.07f, 0.03f, 0.35f, 0.8f, 20 + i); break;
                case "kurbel": b = New(0.3f); for (int i = 0; i < 6; i++) Tone(b, i * 0.045f, 0.03f, 900f, 760f, 0.7f, 0.5f); break;
                case "tier_alpaka": case "tier_reh": b = New(0.7f); Tone(b, 0f, 0.65f, 300f, 380f, 0.6f, 0.3f); break;
                case "tier_schwan": case "tier_pfau": b = New(0.6f); Tone(b, 0f, 0.25f, 300f, 360f, 0.6f, 0.8f); Tone(b, 0.3f, 0.25f, 360f, 300f, 0.5f, 0.8f); break;
                default: b = New(0.3f); for (int i = 0; i < 3; i++) Tone(b, i * 0.08f, 0.06f, 1500f, 1900f, 0.4f, 0.2f); break;
            }
            return Normalize(b, name == "text" ? 0.15f : 0.55f);
        }
    }
}
