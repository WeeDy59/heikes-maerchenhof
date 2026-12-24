using System;
using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    public enum Ease { Linear, OutQuad, InQuad, InOutSine, OutBack, OutElastic, OutBounce }

    /// <summary>Kleine, eigene Tween-Bibliothek für federnde Knöpfe, Fenster und fliegende Ernte-Symbole.</summary>
    public class CozyTween : MonoBehaviour
    {
        private class Job
        {
            public UnityEngine.Object Owner;
            public string Tag;
            public float Delay, Duration, Time;
            public Ease Ease;
            public Action<float> Step;
            public Action Done;
            public bool Dead;
        }

        private static CozyTween instance;
        private readonly List<Job> jobs = new List<Job>();

        private static CozyTween Instance
        {
            get
            {
                if (instance == null)
                {
                    var go = new GameObject("CozyTween");
                    DontDestroyOnLoad(go);
                    instance = go.AddComponent<CozyTween>();
                }
                return instance;
            }
        }

        /// <summary>Lässt einen Wert von 0 nach 1 laufen. Gleicher Besitzer + gleiche Kennung ersetzt den laufenden Tween.</summary>
        public static void Run(UnityEngine.Object owner, string tag, float duration, Ease ease, Action<float> step, Action done = null, float delay = 0f)
        {
            if (!Application.isPlaying || owner == null) return;
            Kill(owner, tag);
            Instance.jobs.Add(new Job { Owner = owner, Tag = tag, Duration = Mathf.Max(0.0001f, duration), Ease = ease, Step = step, Done = done, Delay = delay });
            if (delay <= 0f) step(0f);
        }

        public static void Delay(UnityEngine.Object owner, float seconds, Action done)
        {
            Run(owner, "delay" + Time.frameCount + "_" + UnityEngine.Random.Range(0, 1000000), seconds, Ease.Linear, t => { }, done);
        }

        public static void Kill(UnityEngine.Object owner, string tag)
        {
            if (instance == null) return;
            foreach (Job j in instance.jobs) if (j.Owner == owner && j.Tag == tag) j.Dead = true;
        }

        public static void Pop(Transform t, float from = 0.7f, float duration = 0.32f, float target = 1f)
        {
            if (t == null) return;
            Run(t, "scale", duration, Ease.OutBack, k => t.localScale = Vector3.one * Mathf.LerpUnclamped(from * target, target, k));
        }

        public static void Punch(Transform t, float amount = 0.16f, float duration = 0.3f)
        {
            if (t == null) return;
            Run(t, "scale", duration, Ease.Linear, k =>
            {
                float s = Mathf.Sin(k * Mathf.PI * 3f) * (1f - k) * amount;
                t.localScale = new Vector3(1f + s, 1f - s * 0.7f, 1f);
            }, () => t.localScale = Vector3.one);
        }

        public static void Fade(CanvasGroup g, float to, float duration, Action done = null)
        {
            if (g == null) return;
            float from = g.alpha;
            Run(g, "fade", duration, Ease.OutQuad, k => g.alpha = Mathf.Lerp(from, to, k), done);
        }

        public static void MoveAnchored(RectTransform t, Vector2 to, float duration, Ease ease = Ease.OutBack, Action done = null, float delay = 0f)
        {
            if (t == null) return;
            Vector2 from = t.anchoredPosition;
            Run(t, "move", duration, ease, k => t.anchoredPosition = Vector2.LerpUnclamped(from, to, k), done, delay);
        }

        private void Update()
        {
            float dt = Mathf.Min(Time.unscaledDeltaTime, 0.05f);
            int count = jobs.Count;
            for (int i = 0; i < count; i++)
            {
                Job j = jobs[i];
                if (j.Dead) continue;
                if (j.Owner == null) { j.Dead = true; continue; }
                if (j.Delay > 0f) { j.Delay -= dt; continue; }
                j.Time += dt;
                float k = Mathf.Clamp01(j.Time / j.Duration);
                j.Step(Evaluate(j.Ease, k));
                if (k >= 1f)
                {
                    j.Dead = true;
                    if (j.Done != null) j.Done();
                }
            }
            jobs.RemoveAll(j => j.Dead);
        }

        public static float Evaluate(Ease e, float t)
        {
            switch (e)
            {
                case Ease.OutQuad: return 1f - (1f - t) * (1f - t);
                case Ease.InQuad: return t * t;
                case Ease.InOutSine: return 0.5f - 0.5f * Mathf.Cos(Mathf.PI * t);
                case Ease.OutBack: { float u = t - 1f; return 1f + 2.4f * u * u * u + 1.4f * u * u; }
                case Ease.OutElastic: return t <= 0f ? 0f : t >= 1f ? 1f : Mathf.Pow(2f, -9f * t) * Mathf.Sin((t * 8f - 0.75f) * 2.0944f) + 1f;
                case Ease.OutBounce:
                    if (t < 0.3636f) return 7.5625f * t * t;
                    if (t < 0.7273f) { t -= 0.5455f; return 7.5625f * t * t + 0.75f; }
                    if (t < 0.9091f) { t -= 0.8182f; return 7.5625f * t * t + 0.9375f; }
                    t -= 0.9545f; return 7.5625f * t * t + 0.984375f;
                default: return t;
            }
        }
    }
}
