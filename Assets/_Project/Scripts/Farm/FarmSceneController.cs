using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Baut beim Betreten des Hofs alles Lebendige auf und steuert Gebietswechsel und Rückkehr.</summary>
    public class FarmSceneController : MonoBehaviour
    {
        public static FarmSceneController Instance { get; private set; }

        private void Awake()
        {
            Instance = this;
            GameManager.EnsureSave();
        }

        private void OnDestroy() { if (Instance == this) Instance = null; }

        private void Start()
        {
            SaveData s = GameManager.Save;
            HeikeController h = HeikeVisualBuilder.Build(transform);
            h.transform.position = new Vector3(s.heikeX, s.heikeY, 0f);
            CompanionBird.Create(transform);
            Add<HelperCrew>("Helfer");
            Add<PetController>("Hund und Katze");
            if (!ZoneManager.IsOpen(s.currentZone)) s.currentZone = 1;
            ZoneManager.Instance.Show(s.currentZone);
            FarmCameraController.Instance.CenterOn(h.transform.position + new Vector3(0f, 0.6f, 0f), false);
            if (AudioManager.Instance != null) AudioManager.Instance.PlayMusic(false);
            if (!s.letterRead && DedicationLetterUI.Instance != null) DedicationLetterUI.Instance.Show(null);
            else if (WelcomeBackPopup.Instance != null) WelcomeBackPopup.Instance.CheckReturn();
            if (GitHubUpdateChecker.Instance != null) GitHubUpdateChecker.Instance.Check(false);
        }

        private void Add<T>(string label) where T : Component
        {
            var go = new GameObject(label);
            go.transform.SetParent(transform, false);
            go.AddComponent<T>();
        }

        public void GoTo(int zone)
        {
            if (zone == GameManager.Save.currentZone || !ZoneManager.IsOpen(zone)) return;
            SceneLoader.Cover(() =>
            {
                HeikeController.Instance.Teleport(IsoGrid.ParcelCenter(5) + new Vector2(0f, -0.4f));
                ZoneManager.Instance.Show(zone);
                FarmCameraController.Instance.CenterOn(HeikeController.Instance.transform.position, false);
                GameManager.SaveSoon();
                Resources.UnloadUnusedAssets();
            });
        }

        public void BackToMenu()
        {
            if (GameManager.Instance != null) GameManager.Instance.SaveNow();
            UIWindow.CloseAll();
            SceneLoader.Load("MainMenu");
        }
    }
}
