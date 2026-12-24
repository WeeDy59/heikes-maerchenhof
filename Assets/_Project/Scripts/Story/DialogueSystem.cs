using System;
using System.Collections.Generic;

namespace HeikesMaerchenhof
{
    /// <summary>Warteschlange für Gespräche. Es spricht immer nur eine Runde, die nächste wartet höflich.</summary>
    public static class DialogueSystem
    {
        private class Talk { public string Title; public List<DialogueLine> Lines; public Action Done; }

        private static readonly Queue<Talk> queue = new Queue<Talk>();
        private static bool playing;

        public static bool Busy { get { return playing || queue.Count > 0; } }

        /// <summary>Anzeige der Gespräche; ohne Oberfläche (Testlauf) gelten Gespräche sofort als gelesen.</summary>
        public static Action<string, List<DialogueLine>, Action> Presenter;

        public static void Play(string title, List<DialogueLine> lines, Action done = null)
        {
            queue.Enqueue(new Talk { Title = title, Lines = lines, Done = done });
            Next();
        }

        private static void Next()
        {
            if (playing || queue.Count == 0) return;
            Talk t = queue.Dequeue();
            if (Presenter == null || t.Lines == null || t.Lines.Count == 0)
            {
                if (t.Done != null) t.Done();
                Next();
                return;
            }
            playing = true;
            Presenter(t.Title, t.Lines, () =>
            {
                playing = false;
                if (t.Done != null) t.Done();
                Next();
            });
        }

        public static void Clear() { queue.Clear(); playing = false; }
    }
}
