using System;
using UnityEngine;

namespace HeikesMaerchenhof
{
    public enum DayPhase { Morgen, Tag, Abend, Nacht }

    /// <summary>UTC-Zeitstempel für alle Timer; damit laufen Pflanzen und Backöfen auch bei geschlossener App weiter.</summary>
    public static class GameTime
    {
        /// <summary>Verschiebung in Sekunden, ausschließlich für automatische Testläufe.</summary>
        public static long TestOffset;

        /// <summary>Festgehaltener Zeitpunkt, solange die Arbeit der Helfer für die Zeit bei geschlossener App nachgerechnet wird (0 = normale Uhr).</summary>
        public static long Frozen;

        public static long Now { get { return Frozen > 0 ? Frozen : DateTimeOffset.UtcNow.ToUnixTimeSeconds() + TestOffset; } }
        public static DateTime LocalNow { get { return DateTimeOffset.FromUnixTimeSeconds(Now).LocalDateTime; } }
        public static string Today { get { return LocalNow.ToString("yyyy-MM-dd"); } }

        public static string Format(long seconds)
        {
            if (seconds < 0) seconds = 0;
            if (seconds < 60) return seconds + " Sek.";
            if (seconds < 3600)
            {
                long s = seconds % 60;
                return seconds / 60 + (s > 0 && seconds < 600 ? ":" + s.ToString("00") + " Min." : " Min.");
            }
            long m = seconds % 3600 / 60;
            return seconds / 3600 + (m > 0 ? ":" + m.ToString("00") : "") + " Std.";
        }
    }

    /// <summary>Tageslauf (24 Minuten), Jahreszeit und sanfter Sommerregen.</summary>
    public class TimeManager : MonoBehaviour
    {
        public static TimeManager Instance { get; private set; }
        public const float DayLength = 1440f;

        public float DayProgress { get; private set; }
        public DayPhase Phase { get; private set; }
        public bool Raining { get; private set; }
        public float NightAmount { get; private set; }
        public float EveningAmount { get; private set; }
        public float MorningAmount { get; private set; }

        private float tick;
        private long rainSlot = -1;

        private void Awake() { Instance = this; }
        private void OnDestroy() { if (Instance == this) Instance = null; }

        private void Update()
        {
            tick -= Time.deltaTime;
            if (tick > 0f) return;
            tick = 0.25f;
            Refresh();
        }

        public void Refresh()
        {
            bool sunny = GameManager.Ready && GameManager.Save.settings.alwaysSunny;
            long now = GameTime.Now;
            DayProgress = sunny ? 0.38f : (now % (long)DayLength) / DayLength;
            float p = DayProgress;
            Phase = p < 0.18f ? DayPhase.Morgen : p < 0.62f ? DayPhase.Tag : p < 0.80f ? DayPhase.Abend : DayPhase.Nacht;
            MorningAmount = Mathf.Clamp01(Mathf.InverseLerp(0.20f, 0.06f, p));
            EveningAmount = Mathf.Clamp01(Mathf.InverseLerp(0.58f, 0.70f, p)) * Mathf.Clamp01(Mathf.InverseLerp(0.84f, 0.78f, p));
            NightAmount = Mathf.Clamp01(Mathf.InverseLerp(0.77f, 0.84f, p)) * Mathf.Clamp01(Mathf.InverseLerp(1f, 0.95f, p));

            // Alle 30 Minuten entscheidet der Himmel, ob er 3 Minuten lang die Blumen gießen möchte.
            long slot = now / 1800;
            bool rainy = !sunny && GameManager.Ready && !SeasonEventSystem.Snow && (slot * 7919 + 13) % 10 < 4 && now % 1800 > 600 && now % 1800 < 780;
            if (rainy && !Raining && GameManager.Ready && slot != rainSlot)
            {
                rainSlot = slot;
                Raining = true;
                CropSystem.WaterEverything();
                EventBus.RaiseToast("Ein sanfter Regen gießt all deine Pflanzen!", "icon_wasser");
            }
            Raining = rainy;
        }
    }
}
