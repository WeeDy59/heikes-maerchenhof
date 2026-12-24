using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Baut Heikes Spielfigur auf: Kleid, Gießkanne und (auf Wunsch) der Strohhut mit Erdbeerband.</summary>
    public static class HeikeVisualBuilder
    {
        public static HeikeController Build(Transform parent)
        {
            var go = new GameObject("Heike");
            go.transform.SetParent(parent, false);
            var body = new GameObject("Figur");
            body.transform.SetParent(go.transform, false);
            var r = body.AddComponent<SpriteRenderer>();
            r.sprite = Art.Get(Key("idle_0"));
            var animator = go.AddComponent<HeikeAnimator>();
            animator.Body = r;
            return go.AddComponent<HeikeController>();
        }

        public static string Prefix { get { return GameManager.Ready && GameManager.Save.strawHat ? "heike_hut_" : "heike_"; } }
        public static string Key(string pose) { return Prefix + pose; }
        public static string Portrait(string mood) { return "portrait_" + Prefix + mood; }
    }
}
