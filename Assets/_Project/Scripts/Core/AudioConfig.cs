using System;
using System.Collections.Generic;
using UnityEngine;

namespace HeikesMaerchenhof
{
    [Serializable] public class SoundOverride { public string name; public AudioClip clip; }

    /// <summary>
    /// Musikplätze des Spiels. Der Generator verknüpft „MainMenu_Theme“ und „Gameplay_Theme“ aus Audio/Music automatisch.
    /// Eigene Geräusche aus Audio/SFX_Free ersetzen gleichnamige erzeugte Klänge.
    /// </summary>
    [CreateAssetMenu(menuName = "Heikes Märchenhof/Audio Config")]
    public class AudioConfig : ScriptableObject
    {
        public AudioClip mainMenuTheme;
        public AudioClip gameplayTheme;
        public List<AudioClip> gameplayPlaylist = new List<AudioClip>();
        [Range(0f, 1f)] public float musicVolume = 0.8f;
        public float crossfadeSeconds = 1.8f;
        [Range(0f, 1f)] public float duckedVolume = 0.75f;
        public List<SoundOverride> sounds = new List<SoundOverride>();
    }
}
