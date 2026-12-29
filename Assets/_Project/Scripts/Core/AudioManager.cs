using System.Collections.Generic;
using System.Threading.Tasks;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Musik mit sanfter Überblendung, Naturklänge, Geräusche und Leiserdrehen bei Gesprächen.</summary>
    public class AudioManager : MonoBehaviour
    {
        public static AudioManager Instance { get; private set; }

        [SerializeField] private AudioConfig config;

        private readonly AudioSource[] music = new AudioSource[2];
        private static readonly string[] SoundNames =
        {
            "plopp", "wasser", "saat", "tipp", "auf", "zu", "taler", "glitzer", "bauen", "level", "quest", "seite", "piep", "text",
            "tier_huhn", "tier_kuh", "tier_ente", "tier_ziege", "tier_schaf", "tier_schwein", "tier_eule", "tier_pony", "tier_einhorn", "tier_biene", "tier_alpaka", "tier_schwan", "tier_reh", "tier_pfau", "tier_hund", "tier_katze", "platsch", "kurbel", "rakete", "feuerwerk"
        };
        private Task<Dictionary<string, float[]>> soundTask;
        private AudioSource nature, natureB;
        private readonly List<AudioSource> voices = new List<AudioSource>();
        private readonly Dictionary<string, AudioClip> clips = new Dictionary<string, AudioClip>();
        private readonly Dictionary<string, Task<float[]>> baking = new Dictionary<string, Task<float[]>>();
        private int active, voice, playlistIndex;
        private float fade = 1f, duck = 1f, pauseLeft;
        private bool wantMenu, started;
        private string natureName = "";

        /// <summary>Wird von Fenstern gesetzt: Musik geht um etwa ein Viertel zurück.</summary>
        public static bool Ducked;

        private void Awake()
        {
            if (Instance != null && Instance != this) { Destroy(gameObject); return; }
            Instance = this;
            DontDestroyOnLoad(gameObject);
            if (config == null) config = Resources.Load<AudioConfig>("AudioConfig");
            if (config == null) config = ScriptableObject.CreateInstance<AudioConfig>();
            for (int i = 0; i < 2; i++) music[i] = NewSource();
            nature = NewSource();
            natureB = NewSource();
            nature.loop = natureB.loop = true;
            for (int i = 0; i < 8; i++) voices.Add(NewSource());
            foreach (SoundOverride s in config.sounds) if (s.clip != null) clips[s.name] = s.clip;
            // Alle Geräusche im Hintergrund vorbereiten, damit beim Spielen nichts stockt
            soundTask = Task.Run(() =>
            {
                var d = new Dictionary<string, float[]>();
                foreach (string n in SoundNames) d[n] = ProceduralAudioGenerator.Sound(n);
                return d;
            });
        }

        private void OnDestroy() { if (Instance == this) Instance = null; }

        private AudioSource NewSource()
        {
            var a = gameObject.AddComponent<AudioSource>();
            a.playOnAwake = false;
            a.spatialBlend = 0f;
            return a;
        }

        private static SettingsData Settings { get { return GameManager.Ready ? GameManager.Save.settings : Default; } }
        private static readonly SettingsData Default = new SettingsData();

        public static bool UsesOwnMusic(bool menu)
        {
            return Instance != null && Instance.Theme(menu) != null;
        }

        private AudioClip Theme(bool menu)
        {
            if (menu) return config.mainMenuTheme;
            var list = config.gameplayPlaylist.FindAll(c => c != null);
            if (config.gameplayTheme != null && !list.Contains(config.gameplayTheme)) list.Insert(0, config.gameplayTheme);
            return list.Count == 0 ? null : list[playlistIndex % list.Count];
        }

        public void PlayMusic(bool menu)
        {
            if (started && wantMenu == menu) return;
            wantMenu = menu;
            started = true;
            StartTrack();
        }

        /// <summary>Holt eine eigene Datei oder rechnet die Harfenmusik im Hintergrund aus.</summary>
        private AudioClip GetMusic()
        {
            AudioClip own = Theme(wantMenu);
            return own != null ? own : Bake(wantMenu ? "musik_menu" : "musik_hof");
        }

        private AudioClip Bake(string key)
        {
            AudioClip c;
            if (clips.TryGetValue(key, out c)) return c;
            Task<float[]> task;
            if (!baking.TryGetValue(key, out task))
            {
                task = Task.Run(() => key == "musik_menu" ? ProceduralAudioGenerator.Music(true) : key == "musik_hof" ? ProceduralAudioGenerator.Music(false) : ProceduralAudioGenerator.Nature(key.Substring(6)));
                baking[key] = task;
            }
            if (!task.IsCompleted) return null;
            baking.Remove(key);
            if (task.IsFaulted) return null;
            c = MakeClip(key, task.Result);
            clips[key] = c;
            return c;
        }

        private static AudioClip MakeClip(string name, float[] data)
        {
            AudioClip c = AudioClip.Create(name, data.Length, 1, ProceduralAudioGenerator.Rate, false);
            c.SetData(data, 0);
            return c;
        }

        private bool waiting;

        private void StartTrack()
        {
            AudioClip clip = GetMusic();
            waiting = clip == null;
            if (waiting) return;
            active = 1 - active;
            AudioSource s = music[active];
            s.clip = clip;
            s.loop = Settings.musicPause <= 0.01f && config.gameplayPlaylist.Count < 2;
            s.volume = 0f;
            s.Play();
            fade = 0f;
        }

        private void Update()
        {
            if (Instance != this) return;
            float dt = Time.unscaledDeltaTime;
            if (started && waiting) StartTrack();
            fade = Mathf.Min(1f, fade + dt / Mathf.Max(0.05f, config.crossfadeSeconds));
            duck = Mathf.MoveTowards(duck, Ducked ? config.duckedVolume : 1f, dt * 1.2f);
            float vol = Settings.music * config.musicVolume * duck;
            music[active].volume = vol * Mathf.Sin(fade * Mathf.PI * 0.5f);
            AudioSource old = music[1 - active];
            old.volume = vol * Mathf.Cos(fade * Mathf.PI * 0.5f);
            if (fade >= 1f && old.isPlaying) old.Stop();

            // Lied zu Ende: nur Natur lauschen, dann geht es weiter
            if (started && !waiting && !music[active].isPlaying && !AudioListener.pause && Application.isFocused)
            {
                pauseLeft -= dt;
                if (pauseLeft <= 0f)
                {
                    pauseLeft = Settings.musicPause;
                    playlistIndex++;
                    StartTrack();
                }
            }
            else pauseLeft = Settings.musicPause;
            Nature(dt);
        }

        private void Nature(float dt)
        {
            TimeManager t = TimeManager.Instance;
            string want = t == null ? "tag" : t.Raining ? "regen" : t.NightAmount > 0.5f ? "nacht" : "tag";
            if (want != natureName)
            {
                AudioClip c = Bake("natur_" + want);
                if (c != null)
                {
                    natureName = want;
                    AudioSource x = nature;
                    nature = natureB;
                    natureB = x;
                    nature.clip = c;
                    nature.volume = 0f;
                    nature.Play();
                }
            }
            nature.volume = Mathf.MoveTowards(nature.volume, Settings.nature * 0.5f, dt * 0.4f);
            natureB.volume = Mathf.MoveTowards(natureB.volume, 0f, dt * 0.4f);
            if (natureB.volume <= 0f && natureB.isPlaying) natureB.Stop();
        }

        public static void Play(string name, float pitch = 1f)
        {
            if (Instance == null || Settings.sfx <= 0.001f) return;
            AudioClip c;
            if (!Instance.clips.TryGetValue(name, out c) || c == null)
            {
                float[] ready = null;
                Task<Dictionary<string, float[]>> task = Instance.soundTask;
                if (task != null && !task.IsCompleted) return;
                if (task != null && task.Status == TaskStatus.RanToCompletion) task.Result.TryGetValue(name, out ready);
                c = MakeClip(name, ready ?? ProceduralAudioGenerator.Sound(name));
                Instance.clips[name] = c;
            }
            AudioSource s = Instance.voices[Instance.voice++ % Instance.voices.Count];
            s.pitch = pitch * Random.Range(0.96f, 1.04f);
            s.volume = Settings.sfx;
            s.clip = c;
            s.Play();
        }

        public static void PlayAnimal(string id) { Play("tier_" + id); }
    }
}
