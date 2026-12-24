using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Pünktchen, das Rotkehlchen: flattert Heike hinterher, setzt sich hin, blinzelt und bringt Geschenke.</summary>
    public class CompanionBird : MonoBehaviour
    {
        public static CompanionBird Instance { get; private set; }

        private SpriteRenderer body;
        private SpriteRenderer gift;
        private Vector2 target;
        private float rest;
        private float time;

        public static CompanionBird Create(Transform parent)
        {
            var go = new GameObject("Pünktchen");
            go.transform.SetParent(parent, false);
            var b = go.AddComponent<CompanionBird>();
            b.body = go.AddComponent<SpriteRenderer>();
            var g = new GameObject("Geschenk");
            g.transform.SetParent(go.transform, false);
            b.gift = g.AddComponent<SpriteRenderer>();
            b.gift.sprite = Art.Get("icon_geschenk");
            FarmObject.FitSprite(b.gift, 0.42f);
            g.transform.localPosition = new Vector3(0f, 0.72f, 0f);
            return b;
        }

        private void Awake() { Instance = this; }
        private void OnDestroy() { if (Instance == this) Instance = null; }

        private void Start()
        {
            target = Next();
            transform.position = target;
        }

        private static Vector2 Next()
        {
            Vector2 h = HeikeController.Instance != null ? (Vector2)HeikeController.Instance.transform.position : Vector2.zero;
            return h + new Vector2(Random.Range(0.5f, 1.1f) * (Random.value < 0.5f ? -1f : 1f), Random.Range(-0.35f, 0.35f));
        }

        public bool Hit(Vector2 p) { return (p - (Vector2)transform.position - new Vector2(0f, 0.25f)).sqrMagnitude < 0.16f || gift.enabled && (p - (Vector2)gift.transform.position).sqrMagnitude < 0.12f; }

        public void Tapped()
        {
            if (DecorationSystem.GiftReady) DecorationSystem.TakeGift(transform.position);
            else
            {
                AudioManager.Play("piep");
                if (ParticleEffectsManager.Instance != null) ParticleEffectsManager.Instance.Hearts(transform.position + new Vector3(0f, 0.4f, 0f));
                TipBubble();
            }
        }

        private static void TipBubble()
        {
            var t = GameDatabase.Tips.tips;
            if (t.Count > 0) EventBus.RaiseToast("Piep! " + t[Random.Range(0, t.Count)], "portrait_puenktchen_neugierig");
        }

        private void Update()
        {
            float dt = Time.deltaTime;
            time += dt;
            Vector2 p = transform.position;
            Vector2 d = target - p;
            int frame;
            if (d.magnitude > 0.05f)
            {
                float speed = Mathf.Max(1.8f, d.magnitude * 1.6f);
                p += d.normalized * Mathf.Min(d.magnitude, speed * dt);
                transform.position = new Vector3(p.x, p.y, 0f);
                body.flipX = d.x < 0f;
                frame = Mathf.Repeat(time, 0.2f) < 0.1f ? 3 : 4;
            }
            else
            {
                frame = Mathf.Repeat(time, 3.1f) < 0.15f ? 1 : Mathf.Repeat(time, 5.3f) < 0.3f ? 2 : 0;
                rest -= dt;
                bool far = HeikeController.Instance != null && ((Vector2)HeikeController.Instance.transform.position - p).magnitude > 2.6f;
                if (rest <= 0f || far) { target = Next(); rest = Random.Range(5f, 11f); }
            }
            body.sprite = Art.Get("puenktchen_" + frame);
            body.sortingOrder = IsoGrid.SortOrder(p.y) + 6;
            gift.enabled = GameManager.Ready && DecorationSystem.GiftReady;
            gift.sortingOrder = 24002;
        }
    }
}
