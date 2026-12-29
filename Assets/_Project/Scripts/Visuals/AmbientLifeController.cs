using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Kleines Leben überall: Schmetterlinge, Bienen, Vögel, Wolkenschatten, Glühwürmchen, Schornsteinrauch, Laub und Schnee.</summary>
    public class AmbientLifeController : MonoBehaviour
    {
        private class Flyer { public SpriteRenderer R; public Vector2 Pos, Goal; public float Phase, Speed; public int Kind; }

        private readonly List<Flyer> flyers = new List<Flyer>();
        private readonly List<SpriteRenderer> clouds = new List<SpriteRenderer>();
        private static readonly int SnowId = Shader.PropertyToID("_HeikesSchnee");
        private float smoke, season, bird;
        private bool snowing;

        private void Start()
        {
            for (int i = 0; i < 6; i++) flyers.Add(NewFlyer("fx_falter_" + (1 + i % 3), 0));
            for (int i = 0; i < 4; i++) flyers.Add(NewFlyer("fx_biene", 1));
            for (int i = 0; i < 12; i++) flyers.Add(NewFlyer("fx_gluehwurm", 2));
            for (int i = 0; i < 3; i++)
            {
                SpriteRenderer c = New("Wolkenschatten", "fx_wolkenschatten", 19000);
                c.transform.position = new Vector3(Random.Range(-14f, 14f), Random.Range(-7f, 6f), 0f);
                clouds.Add(c);
            }
        }

        private SpriteRenderer New(string name, string key, int order)
        {
            var go = new GameObject(name);
            go.transform.SetParent(transform, false);
            var r = go.AddComponent<SpriteRenderer>();
            r.sprite = Art.Get(key);
            r.sortingOrder = order;
            return r;
        }

        private Flyer NewFlyer(string key, int kind)
        {
            var f = new Flyer { R = New("Falter", key, kind == 2 ? 21500 : 18000), Kind = kind, Phase = Random.value * 10f, Speed = kind == 0 ? 0.55f : kind == 1 ? 0.8f : 0.25f };
            f.Pos = Spot();
            f.Goal = Spot();
            return f;
        }

        private static Vector2 Spot() { return new Vector2(Random.Range(-12f, 12f), Random.Range(-7f, 6f)); }

        /// <summary>Bienen und Falter besuchen am liebsten blühende Beete und Bäume.</summary>
        private static Vector2 Blossom()
        {
            if (FarmGridManager.Instance == null || Random.value < 0.35f) return Spot();
            var list = new List<FarmObject>();
            foreach (FarmObject v in FarmGridManager.Instance.Views)
                if (v != null && (v.Def.Kind == BuildKind.Tree || v.Data.crop.Length > 0 || v.Data.id == "stall_biene" || v.Data.id == "deko_schmetterlingsbusch")) list.Add(v);
            if (list.Count == 0) return Spot();
            return (Vector2)list[Random.Range(0, list.Count)].transform.position + new Vector2(Random.Range(-0.3f, 0.3f), Random.Range(0.3f, 1f));
        }

        private void Update()
        {
            TimeManager t = TimeManager.Instance;
            if (t == null || !GameManager.Ready) return;
            float dt = Time.deltaTime;
            foreach (Flyer f in flyers)
            {
                f.Phase += dt;
                float show = f.Kind == 2 ? t.NightAmount : (1f - t.NightAmount) * (t.Raining ? 0f : 1f);
                f.R.enabled = show > 0.02f;
                if (!f.R.enabled) continue;
                Vector2 d = f.Goal - f.Pos;
                if (d.magnitude < 0.15f) f.Goal = f.Kind == 2 ? Spot() : Blossom();
                else f.Pos += d.normalized * (f.Speed * dt);
                float bob = Mathf.Sin(f.Phase * (f.Kind == 1 ? 7f : 3f)) * (f.Kind == 1 ? 0.05f : 0.14f);
                f.R.transform.position = new Vector3(f.Pos.x + Mathf.Sin(f.Phase * 1.3f) * 0.2f, f.Pos.y + bob, 0f);
                float flap = f.Kind == 0 ? 0.35f + 0.65f * Mathf.Abs(Mathf.Sin(f.Phase * 11f)) : 1f;
                f.R.transform.localScale = new Vector3(flap * (d.x < 0f ? -1f : 1f), 1f, 1f);
                float a = f.Kind == 2 ? show * (0.55f + 0.45f * Mathf.Sin(f.Phase * 2.3f)) : show;
                f.R.color = new Color(1f, 1f, 1f, a);
            }
            foreach (SpriteRenderer c in clouds)
            {
                Vector3 p = c.transform.position + new Vector3(0.28f * dt, 0.03f * dt, 0f);
                if (p.x > 18f) p = new Vector3(-18f, Random.Range(-7f, 6f), 0f);
                c.transform.position = p;
                c.color = new Color(1f, 1f, 1f, 0.55f * (1f - t.NightAmount));
            }
            Smoke(dt);
            Season(dt);
            if (SeasonEventSystem.NewYear) NewYearSystem.Ambient(dt);
            Birds(dt, t);
        }

        private void Smoke(float dt)
        {
            smoke -= dt;
            if (smoke > 0f || FarmGridManager.Instance == null || ParticleEffectsManager.Instance == null) return;
            smoke = 0.9f;
            foreach (FarmObject v in FarmGridManager.Instance.Views)
            {
                if (v == null || v.Data.id != "haus") continue;
                Vector2 o = v.Data.level == 1 ? new Vector2(-0.1f, 1.75f) : v.Data.level == 2 ? new Vector2(0.55f, 2.35f) : new Vector2(0.55f, 2.75f);
                ParticleEffectsManager.Instance.Smoke((Vector2)v.transform.position + o);
            }
        }

        private void Season(float dt)
        {
            Shader.SetGlobalFloat(SnowId, SeasonEventSystem.Snow ? 1f : 0f);
            season -= dt;
            if (season > 0f || ParticleEffectsManager.Instance == null || FarmCameraController.Instance == null) return;
            string effect = SeasonEventSystem.Current.effect;
            bool snow = SeasonEventSystem.Snow;
            season = snow ? 0.09f : 0.8f;
            Camera c = FarmCameraController.Instance.Cam;
            float h = c.orthographicSize;
            if (snow) { Snow(c, h); return; }
            Vector2 at = (Vector2)c.transform.position + new Vector2(Random.Range(-1.1f, 1.1f) * h * c.aspect, h * 1.05f);
            string key = effect == "laub" ? "fx_blatt" : effect == "blueten" ? "fx_bluete_rosa" : "fx_bluete_weiss";
            ParticleEffectsManager.Instance.Emit(key, at, new Vector2(Random.Range(-0.3f, 0.2f), -Random.Range(0.6f, 1.1f)), 0f, h * 2.2f, Random.Range(0.6f, 1.1f), 0f, Random.Range(-60f, 60f), 0.3f, 22000, 0.9f);
        }

        /// <summary>Winterzauber: weiche Schneebällchen und kleine Schneesterne. Beim ersten Blick schneit es schon überall.</summary>
        private void Snow(Camera c, float h)
        {
            int n = snowing ? 1 : 70;
            for (int i = 0; i < n; i++)
            {
                float up = snowing ? 1.08f : Random.Range(-0.9f, 1.08f);
                Vector2 at = (Vector2)c.transform.position + new Vector2(Random.Range(-1.15f, 1.15f) * h * c.aspect, h * up);
                bool star = Random.value < 0.3f;
                float fall = Random.Range(0.55f, 1.05f) * h * 0.2f;
                ParticleEffectsManager.Instance.Emit(star ? "fx_flocke" : "fx_schnee", at, new Vector2(Random.Range(-0.25f, 0.2f), -fall), 0f, h * (up + 1.1f) / fall, star ? Random.Range(0.7f, 1.25f) : Random.Range(0.9f, 2f), 0f, star ? Random.Range(-40f, 40f) : 0f, 0.3f, 22000, 0.95f);
            }
            snowing = true;
        }

        private void Birds(float dt, TimeManager t)
        {
            bird -= dt;
            if (bird > 0f || t.NightAmount > 0.4f || ParticleEffectsManager.Instance == null) return;
            bird = Random.Range(14f, 30f);
            float y = Random.Range(3f, 9f);
            for (int i = 0; i < 4; i++) ParticleEffectsManager.Instance.Emit("fx_vogel", new Vector2(-15f - i * 0.7f, y - Mathf.Abs(i - 1) * 0.4f), new Vector2(1.7f, 0.12f), 0f, 18f, 0.7f, 0f, 0f, 0.05f, 22500, 0.8f);
        }
    }
}
