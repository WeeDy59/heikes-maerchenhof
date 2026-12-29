using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Morgentau, Sonnenschein, goldener Abend und Laternennacht – dazu Sommerregen und die Stimmung der Jahreszeit.</summary>
    public class DayNightWeatherController : MonoBehaviour
    {
        private SpriteRenderer overlay;
        private readonly SpriteRenderer[] glows = new SpriteRenderer[24];
        private float drop;

        private static readonly Color Clear = new Color(1f, 0.95f, 0.8f, 0f);
        private static readonly Color Morning = new Color(1f, 0.86f, 0.82f, 0.16f);
        private static readonly Color Evening = new Color(1f, 0.56f, 0.24f, 0.20f);
        private static readonly Color Night = new Color(0.10f, 0.12f, 0.38f, 0.50f);
        private static readonly Color Festival = new Color(0.05f, 0.06f, 0.24f, 0.66f);
        private float show;
        private static readonly Color Rain = new Color(0.45f, 0.55f, 0.68f, 0.16f);

        private void Awake()
        {
            overlay = New("Lichtstimmung", "fx_overlay", 20000);
            for (int i = 0; i < glows.Length; i++)
            {
                glows[i] = New("Lichtschein", "fx_licht", 21000);
                glows[i].gameObject.SetActive(false);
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

        private void LateUpdate()
        {
            TimeManager t = TimeManager.Instance;
            FarmCameraController cam = FarmCameraController.Instance;
            if (t == null || cam == null) return;
            Color c = Color.Lerp(Clear, Morning, t.MorningAmount);
            c = Color.Lerp(c, Evening, t.EveningAmount);
            c = Color.Lerp(c, Night, t.NightAmount);
            if (t.Raining) c = Color.Lerp(c, Rain, 0.6f);
            ParticleEffectsManager fx = ParticleEffectsManager.Instance;
            show = Mathf.MoveTowards(show, fx != null && fx.DarkUntil > Time.time ? 1f : 0f, Time.deltaTime * 1.4f);
            c = Color.Lerp(c, Festival, show);
            overlay.color = Color.Lerp(overlay.color, c, 1f - Mathf.Exp(-2f * Time.deltaTime));
            Vector3 p = cam.transform.position;
            overlay.transform.position = new Vector3(p.x, p.y, 0f);
            float h = cam.Cam.orthographicSize * 2.2f;
            Vector3 size = overlay.sprite != null ? overlay.sprite.bounds.size : Vector3.one;
            overlay.transform.localScale = new Vector3(h * cam.Cam.aspect / size.x, h / size.y, 1f);
            Glows(Mathf.Max(show, t.NightAmount, t.EveningAmount * 0.45f));
            if (t.Raining) RainDrops(cam);
        }

        /// <summary>Laternen, Fenster und Leuchtpflanzen bekommen abends einen warmen Schein.</summary>
        private void Glows(float amount)
        {
            int n = 0;
            if (amount > 0.02f && FarmGridManager.Instance != null)
            {
                foreach (FarmObject v in FarmGridManager.Instance.Views)
                {
                    if (n >= glows.Length || v == null) break;
                    float size = 0f;
                    float up = 0.6f;
                    string id = v.Data.id;
                    if (id.Contains("laterne") || id == "deko_lichterbaum" || id == "deko_maerchenpilz") { size = 1f; up = 0.7f; }
                    else if (id == "haus" || id.StartsWith("ws_") || id == "deko_feenbrunnen" || id == "deko_wunschbaum") { size = 1.15f; up = 0.5f; }
                    else if (v.Data.crop == "gluehkuerbis" || v.Data.crop == "mondbeere") { size = 0.5f; up = 0.2f; }
                    if (size <= 0f) continue;
                    SpriteRenderer g = glows[n++];
                    g.gameObject.SetActive(true);
                    g.transform.position = v.transform.position + new Vector3(0f, up, 0f);
                    float flicker = 1f + Mathf.Sin(Time.time * 3f + v.Data.uid) * 0.04f;
                    g.transform.localScale = Vector3.one * (size * flicker);
                    g.color = new Color(1f, 1f, 1f, amount * 0.9f);
                }
            }
            for (int i = n; i < glows.Length; i++) if (glows[i].gameObject.activeSelf) glows[i].gameObject.SetActive(false);
        }

        private void RainDrops(FarmCameraController cam)
        {
            if (ParticleEffectsManager.Instance == null) return;
            drop -= Time.deltaTime;
            if (drop > 0f) return;
            drop = 0.03f;
            float h = cam.Cam.orthographicSize;
            float w = h * cam.Cam.aspect;
            Vector2 m = cam.transform.position;
            for (int i = 0; i < 2; i++)
                ParticleEffectsManager.Instance.Emit("fx_regen", m + new Vector2(Random.Range(-w, w * 1.2f), h * 1.1f), new Vector2(-1.3f, -10f), 0f, h * 0.19f, Random.Range(0.6f, 1f), 0f, 0f, 0f, 23000, 0.75f);
        }
    }
}
