using UnityEngine;

namespace HeikesMaerchenhof
{
    /// <summary>Kamera: schieben mit sanftem Nachlauf, zoomen zum Fingerpunkt, immer innerhalb der Landschaft.</summary>
    [RequireComponent(typeof(Camera))]
    public class FarmCameraController : MonoBehaviour
    {
        public static FarmCameraController Instance { get; private set; }
        public Camera Cam { get; private set; }

        private Vector2 velocity;
        private bool dragging;
        private const float MinSize = 2.4f;
        private static readonly Rect World = Rect.MinMaxRect(-14f, -8.5f, 14f, 10.5f);

        private void Awake()
        {
            Instance = this;
            Cam = GetComponent<Camera>();
            Cam.orthographic = true;
            Cam.orthographicSize = 4.1f;
            Cam.backgroundColor = new Color(0.55f, 0.76f, 0.42f);
        }

        private void OnDestroy() { if (Instance == this) Instance = null; }

        private float MaxSize { get { return Mathf.Min(World.height * 0.5f, World.width * 0.5f / Mathf.Max(0.5f, Cam.aspect)) - 0.01f; } }

        public Vector2 ToWorld(Vector2 screen)
        {
            Vector3 w = Cam.ScreenToWorldPoint(new Vector3(screen.x, screen.y, -transform.position.z));
            return new Vector2(w.x, w.y);
        }

        public Vector2 ToScreen(Vector3 world) { return Cam.WorldToScreenPoint(world); }

        public void Drag(Vector2 screenDelta)
        {
            float k = Cam.orthographicSize * 2f / Mathf.Max(1, Screen.height);
            Vector2 d = -screenDelta * k;
            dragging = true;
            velocity = Vector2.Lerp(velocity, d / Mathf.Max(0.005f, Time.unscaledDeltaTime), 0.4f);
            Move(d);
        }

        public void EndDrag() { dragging = false; }
        public void Stop() { velocity = Vector2.zero; }

        public void Zoom(float factor, Vector2 screenPoint)
        {
            Vector2 before = ToWorld(screenPoint);
            Cam.orthographicSize = Mathf.Clamp(Cam.orthographicSize * factor, MinSize, MaxSize);
            Move(before - ToWorld(screenPoint));
        }

        public void Move(Vector2 d)
        {
            Vector3 p = transform.position + new Vector3(d.x, d.y, 0f);
            float h = Cam.orthographicSize;
            float w = h * Cam.aspect;
            p.x = World.width > 2f * w ? Mathf.Clamp(p.x, World.xMin + w, World.xMax - w) : World.center.x;
            p.y = World.height > 2f * h ? Mathf.Clamp(p.y, World.yMin + h, World.yMax - h) : World.center.y;
            transform.position = p;
        }

        public void CenterOn(Vector2 world, bool smooth = true)
        {
            Stop();
            Vector2 from = transform.position;
            if (!smooth) { Move(world - from); return; }
            CozyTween.Run(this, "center", 0.5f, Ease.InOutSine, t =>
            {
                Vector2 want = Vector2.Lerp(from, world, t);
                Move(want - (Vector2)transform.position);
            });
        }

        private void LateUpdate()
        {
            if (Cam.orthographicSize > MaxSize) Cam.orthographicSize = MaxSize;
            if (!dragging && velocity.sqrMagnitude > 0.0004f)
            {
                Move(velocity * Time.unscaledDeltaTime);
                velocity *= Mathf.Exp(-5f * Time.unscaledDeltaTime);
            }
            else Move(Vector2.zero);
        }
    }
}
