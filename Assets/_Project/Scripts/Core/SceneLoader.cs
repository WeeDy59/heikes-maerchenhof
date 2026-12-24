using UnityEngine;
using UnityEngine.SceneManagement;
using UnityEngine.UI;

namespace HeikesMaerchenhof
{
    /// <summary>Weicher Szenenwechsel mit cremefarbener Blende.</summary>
    public class SceneLoader : MonoBehaviour
    {
        private static SceneLoader instance;
        private CanvasGroup group;
        private bool busy;

        private static SceneLoader Instance
        {
            get
            {
                if (instance != null) return instance;
                var go = new GameObject("Blende");
                DontDestroyOnLoad(go);
                instance = go.AddComponent<SceneLoader>();
                var c = go.AddComponent<Canvas>();
                c.renderMode = RenderMode.ScreenSpaceOverlay;
                c.sortingOrder = 1000;
                go.AddComponent<GraphicRaycaster>();
                var img = new GameObject("Farbe", typeof(RectTransform)).AddComponent<Image>();
                img.transform.SetParent(go.transform, false);
                img.rectTransform.anchorMin = Vector2.zero;
                img.rectTransform.anchorMax = Vector2.one;
                img.rectTransform.offsetMin = img.rectTransform.offsetMax = Vector2.zero;
                img.color = new Color(1f, 0.95f, 0.84f);
                instance.group = go.AddComponent<CanvasGroup>();
                instance.group.alpha = 0f;
                instance.group.blocksRaycasts = false;
                return instance;
            }
        }

        /// <summary>Blendet zu, führt etwas aus (zum Beispiel einen Gebietswechsel) und blendet wieder auf.</summary>
        public static void Cover(System.Action middle)
        {
            SceneLoader l = Instance;
            if (l.busy) return;
            l.busy = true;
            l.group.blocksRaycasts = true;
            CozyTween.Run(l, "blende", 0.28f, Ease.OutQuad, t => l.group.alpha = t, () =>
            {
                middle();
                CozyTween.Run(l, "blende2", 0.4f, Ease.InQuad, t => l.group.alpha = 1f - t, () => { l.group.blocksRaycasts = false; l.busy = false; }, 0.12f);
            });
        }

        public static void Load(string scene) { Cover(() => SceneManager.LoadScene(scene)); }
    }
}
