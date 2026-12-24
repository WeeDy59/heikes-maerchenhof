using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Leichtgewichtige, wiederverwendete Sprite-Partikel: Blüten, Herzen, Tropfen, Funkeln, Rauch und Schnee.</summary>
    public class ParticleEffectsManager : MonoBehaviour
    {
        public static ParticleEffectsManager Instance { get; private set; }

        private class P
        {
            public SpriteRenderer R;
            public Vector2 Pos, Vel;
            public float Gravity, Life, Max, Size, Grow, Spin, Sway, Alpha;
        }

        private readonly List<P> live = new List<P>();
        private ObjectPool<SpriteRenderer> pool;
        private const int Limit = 260;

        private void Awake()
        {
            Instance = this;
            pool = new ObjectPool<SpriteRenderer>(Create, 40);
        }

        private void OnDestroy() { if (Instance == this) Instance = null; }

        private SpriteRenderer Create()
        {
            var go = new GameObject("Partikel");
            go.transform.SetParent(transform, false);
            return go.AddComponent<SpriteRenderer>();
        }

        public void Emit(string sprite, Vector2 pos, Vector2 vel, float gravity, float life, float size, float grow = 0f, float spin = 0f, float sway = 0f, int order = 23500, float alpha = 1f)
        {
            if (live.Count >= Limit) return;
            SpriteRenderer r = pool.Get();
            r.sprite = Art.Get(sprite);
            r.sortingOrder = order;
            r.color = new Color(1f, 1f, 1f, alpha);
            r.transform.position = new Vector3(pos.x, pos.y, 0f);
            r.transform.localScale = Vector3.one * size;
            r.transform.rotation = Quaternion.Euler(0f, 0f, spin != 0f ? Random.Range(0f, 360f) : 0f);
            live.Add(new P { R = r, Pos = pos, Vel = vel, Gravity = gravity, Max = life, Size = size, Grow = grow, Spin = spin, Sway = sway, Alpha = alpha });
        }

        private void Update()
        {
            float dt = Time.deltaTime;
            for (int i = live.Count - 1; i >= 0; i--)
            {
                P p = live[i];
                p.Life += dt;
                if (p.Life >= p.Max)
                {
                    pool.Return(p.R);
                    live[i] = live[live.Count - 1];
                    live.RemoveAt(live.Count - 1);
                    continue;
                }
                p.Vel.y -= p.Gravity * dt;
                p.Pos += p.Vel * dt;
                float t = p.Life / p.Max;
                Transform tr = p.R.transform;
                tr.position = new Vector3(p.Pos.x + Mathf.Sin(p.Life * 2.4f + p.Max * 9f) * p.Sway, p.Pos.y, 0f);
                if (p.Spin != 0f) tr.Rotate(0f, 0f, p.Spin * dt);
                tr.localScale = Vector3.one * (p.Size * (1f + p.Grow * t));
                float a = Mathf.Min(1f, t * 8f) * Mathf.Min(1f, (1f - t) * 3f) * p.Alpha;
                p.R.color = new Color(1f, 1f, 1f, a);
            }
        }

        public void Burst(string sprite, Vector2 at, int count, float radius)
        {
            for (int i = 0; i < count; i++)
            {
                float a = Random.Range(0f, 6.283f);
                float s = Random.Range(0.4f, 1.3f);
                Emit(sprite, at + new Vector2(Mathf.Cos(a), Mathf.Sin(a) * 0.5f) * radius * Random.value, new Vector2(Mathf.Cos(a) * s, 0.6f + s), 2.6f, Random.Range(0.5f, 0.95f), Random.Range(0.6f, 1.1f), 0f, Random.Range(-160f, 160f));
            }
        }

        public void Hearts(Vector2 at) { for (int i = 0; i < 6; i++) Emit("fx_herz", at + new Vector2(Random.Range(-0.5f, 0.5f), Random.Range(-0.1f, 0.2f)), new Vector2(Random.Range(-0.15f, 0.15f), Random.Range(0.5f, 0.9f)), 0f, Random.Range(0.9f, 1.5f), Random.Range(0.55f, 1f), 0.3f, 0f, 0.06f); }
        public void Drops(Vector2 at) { for (int i = 0; i < 9; i++) Emit("fx_tropfen", at + new Vector2(Random.Range(-0.4f, 0.4f), Random.Range(0.4f, 0.7f)), new Vector2(Random.Range(-0.1f, 0.1f), 0f), 3.4f, Random.Range(0.35f, 0.55f), Random.Range(0.6f, 1f)); }
        public void Sparkle(Vector2 at) { Emit("fx_funkel", at, new Vector2(0f, 0.12f), 0f, 0.9f, Random.Range(0.35f, 0.7f), 0.4f, 30f); }
        public void Smoke(Vector2 at) { Emit("fx_rauch", at, new Vector2(Random.Range(0.05f, 0.16f), Random.Range(0.35f, 0.5f)), 0f, 2.6f, 0.4f, 1.8f, 14f, 0.05f, 9000, 0.7f); }
        public void Leaves(Vector2 at, int n) { for (int i = 0; i < n; i++) Emit("fx_blatt_gruen", at + new Vector2(Random.Range(-2.6f, 2.6f), Random.Range(-1.6f, 1.6f)), new Vector2(Random.Range(-0.8f, 0.8f), Random.Range(0.8f, 2f)), 2.4f, Random.Range(0.8f, 1.4f), Random.Range(0.7f, 1.3f), 0f, Random.Range(-220f, 220f)); }

        /// <summary>Blütenregen über den ganzen Bildschirm, zum Beispiel beim Level-Aufstieg.</summary>
        public void PetalRain(int n)
        {
            if (FarmCameraController.Instance == null) return;
            Camera c = FarmCameraController.Instance.Cam;
            Vector2 m = c.transform.position;
            float h = c.orthographicSize;
            float w = h * c.aspect;
            string[] kinds = { "fx_bluete_rosa", "fx_bluete_weiss", "fx_bluete_rot" };
            for (int i = 0; i < n; i++) Emit(kinds[i % 3], m + new Vector2(Random.Range(-w, w), h + Random.Range(0f, h)), new Vector2(Random.Range(-0.3f, 0.3f), -Random.Range(1.2f, 2.4f)), 0f, Random.Range(2.5f, 4f), Random.Range(0.7f, 1.4f), 0f, Random.Range(-90f, 90f), 0.25f, 26000);
        }
    }
}
