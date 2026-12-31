using System;
using System.IO;
using System.Security.Cryptography;
using System.Text;
using System.Threading.Tasks;
using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>
    /// Ausfallsicheres Speichern: erst savegame.tmp schreiben und prüfen, dann savegame.json nach savegame.bak
    /// sichern und zuletzt austauschen. Beim Laden hilft die Sicherung, falls doch einmal etwas beschädigt ist.
    /// </summary>
    public static class SaveManager
    {
        private const string Header = "HMH1";
        private static string folder;

        public static string Folder
        {
            get { return string.IsNullOrEmpty(folder) ? Application.persistentDataPath : folder; }
            set { folder = value; }
        }
        private static string MainFile { get { return Path.Combine(Folder, "savegame.json"); } }
        private static string BackupFile { get { return Path.Combine(Folder, "savegame.bak"); } }
        private static string TempFile { get { return Path.Combine(Folder, "savegame.tmp"); } }

        public static bool HasSave { get { return File.Exists(MainFile) || File.Exists(BackupFile) || File.Exists(TempFile); } }

        private static readonly object fileLock = new object();
        private static Task running;

        public static bool Write(SaveData data)
        {
            data.lastSaved = GameTime.Now;
            return WriteJson(JsonUtility.ToJson(data), Folder);
        }

        /// <summary>Speichert ohne Ruckler: Nur das Umwandeln läuft im Spiel, Prüfsumme und Dateien im Hintergrund.</summary>
        public static void WriteInBackground(SaveData data)
        {
            if (running != null && !running.IsCompleted) return;
            data.lastSaved = GameTime.Now;
            string json = JsonUtility.ToJson(data);
            string path = Folder;
            running = Task.Run(() => WriteJson(json, path));
        }

        private static bool WriteJson(string text, string path)
        {
            lock (fileLock) return WriteLocked(text, path);
        }

        private static bool WriteLocked(string text, string path)
        {
            string MainFile = Path.Combine(path, "savegame.json");
            string BackupFile = Path.Combine(path, "savegame.bak");
            string TempFile = Path.Combine(path, "savegame.tmp");
            try
            {
                string packed = Pack(text);
                Directory.CreateDirectory(path);
                File.WriteAllText(TempFile, packed, new UTF8Encoding(false));
                string json;
                if (!TryUnpack(File.ReadAllText(TempFile, Encoding.UTF8), out json)) return false;
                if (File.Exists(MainFile))
                {
                    string old;
                    if (TryUnpack(File.ReadAllText(MainFile, Encoding.UTF8), out old)) File.Copy(MainFile, BackupFile, true);
                    File.Delete(MainFile);
                }
                File.Move(TempFile, MainFile);
                return true;
            }
            catch (Exception e)
            {
                Debug.LogWarning("Speichern nicht möglich: " + e.Message);
                return false;
            }
        }

        public static SaveData Read()
        {
            // savegame.tmp ist nur dann übrig, wenn die App genau beim Austauschen beendet wurde.
            foreach (string file in new[] { MainFile, TempFile, BackupFile })
            {
                try
                {
                    if (!File.Exists(file)) continue;
                    string json;
                    if (!TryUnpack(File.ReadAllText(file, Encoding.UTF8), out json)) continue;
                    SaveData data = JsonUtility.FromJson<SaveData>(json);
                    if (IsPlausible(data)) return data;
                }
                catch (Exception e)
                {
                    Debug.LogWarning("Spielstand nicht lesbar (" + Path.GetFileName(file) + "): " + e.Message);
                }
            }
            return null;
        }

        public static void DeleteAll()
        {
            // Erst warten, bis ein Speichern im Hintergrund fertig ist. Sonst käme der alte Hof gleich wieder.
            lock (fileLock)
            foreach (string file in new[] { MainFile, BackupFile, TempFile })
            {
                try { if (File.Exists(file)) File.Delete(file); }
                catch (Exception e) { Debug.LogWarning("Löschen nicht möglich: " + e.Message); }
            }
        }

        /// <summary>Kompletter Spielstand als Text zum Kopieren.</summary>
        public static string ExportCode(SaveData data)
        {
            return Convert.ToBase64String(Encoding.UTF8.GetBytes(Pack(JsonUtility.ToJson(data))));
        }

        public static SaveData ImportCode(string code)
        {
            if (string.IsNullOrWhiteSpace(code)) return null;
            try
            {
                var clean = new StringBuilder(code.Length);
                foreach (char c in code) if (!char.IsWhiteSpace(c)) clean.Append(c);
                string json;
                if (!TryUnpack(Encoding.UTF8.GetString(Convert.FromBase64String(clean.ToString())), out json)) return null;
                SaveData data = JsonUtility.FromJson<SaveData>(json);
                return IsPlausible(data) ? data : null;
            }
            catch (Exception)
            {
                return null;
            }
        }

        private static bool IsPlausible(SaveData d) { return d != null && d.version >= 1 && d.level >= 1 && d.objects != null && d.zones != null && d.zones.Count > 0; }

        private static string Pack(string json) { return Header + "|" + Checksum(json) + "|" + json; }

        private static bool TryUnpack(string text, out string json)
        {
            json = null;
            if (string.IsNullOrEmpty(text)) return false;
            string[] parts = text.Split(new[] { '|' }, 3);
            if (parts.Length != 3 || parts[0] != Header || Checksum(parts[2]) != parts[1]) return false;
            json = parts[2];
            return true;
        }

        private static string Checksum(string s)
        {
            using (SHA256 sha = SHA256.Create())
            {
                byte[] hash = sha.ComputeHash(Encoding.UTF8.GetBytes(s));
                var sb = new StringBuilder(24);
                for (int i = 0; i < 12; i++) sb.Append(hash[i].ToString("x2"));
                return sb.ToString();
            }
        }
    }
}
