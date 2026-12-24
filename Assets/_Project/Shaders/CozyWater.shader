// Lebendiges Wasser direkt im Landschaftsbild: Blaue Flächen bekommen sanfte Wellen und Sonnenglitzer, der Himmel bleibt ruhig.
Shader "Heikes Maerchenhof/CozyWater"
{
    Properties
    {
        _MainTex ("Bild", 2D) = "white" {}
        [HideInInspector] _Color ("Tint", Color) = (1,1,1,1)
        _WaveStrength ("Wellen", Range(0, 0.004)) = 0.0011
        _WaveSpeed ("Tempo", Range(0, 4)) = 1.1
        _Sparkle ("Glitzer", Range(0, 1)) = 0.5
        _SkyLine ("Himmel ab Bildhöhe", Range(0, 1)) = 0.965
    }

    SubShader
    {
        Tags { "Queue" = "Transparent" "RenderType" = "Transparent" "RenderPipeline" = "UniversalPipeline" }

        Blend SrcAlpha OneMinusSrcAlpha, One OneMinusSrcAlpha
        Cull Off
        ZWrite Off

        Pass
        {
            HLSLPROGRAM
            #include "Packages/com.unity.render-pipelines.universal/Shaders/2D/Include/Core2D.hlsl"

            #pragma vertex StoryVertex
            #pragma fragment StoryFragment

            struct Attributes
            {
                COMMON_2D_INPUTS
                half4 color : COLOR;
                UNITY_SKINNED_VERTEX_INPUTS
            };

            struct Varyings
            {
                COMMON_2D_OUTPUTS
                half4 color : COLOR;
            };

            #include "Packages/com.unity.render-pipelines.universal/Shaders/2D/Include/2DCommon.hlsl"

            #pragma multi_compile_instancing

            CBUFFER_START(UnityPerMaterial)
                half4 _Color;
                half _WaveStrength;
                half _WaveSpeed;
                half _Sparkle;
                half _SkyLine;
            CBUFFER_END

            // 1 = Winterzauber: Die grüne Wiese liegt unter Schnee, Wege, Blumen und Wasser bleiben frei.
            half _HeikesSchnee;

            Varyings StoryVertex(Attributes input)
            {
                UNITY_SKINNED_VERTEX_COMPUTE(input);
                SetUpSpriteInstanceProperties();
                input.positionOS = UnityFlipSprite(input.positionOS, unity_SpriteProps.xy);

                Varyings o = CommonUnlitVertex(input);
                o.color = input.color * _Color * unity_SpriteColor;
                return o;
            }

            half4 StoryFragment(Varyings input) : SV_Target
            {
                float2 uv = input.uv;
                half4 still = SAMPLE_TEXTURE2D(_MainTex, sampler_MainTex, uv);
                // Leuchtendes Blau = Wasser. Lila, Grün und Wege fallen heraus.
                half water = smoothstep(0.16, 0.32, still.b - still.r) * smoothstep(-0.02, 0.10, still.b - still.g + 0.12) * smoothstep(0.55, 0.75, still.g);
                water *= 1.0 - smoothstep(_SkyLine - 0.01, _SkyLine, uv.y);
                float t = _Time.y * _WaveSpeed;
                float2 wave = float2(sin(uv.y * 420.0 + t * 1.7) + sin(uv.x * 130.0 + t), cos(uv.x * 260.0 + t * 1.3)) * _WaveStrength;
                half4 c = lerp(still, SAMPLE_TEXTURE2D(_MainTex, sampler_MainTex, uv + wave * water), water);
                half glint = sin(uv.x * 310.0 + t * 1.1) * sin(uv.y * 520.0 - t * 0.9) * sin((uv.x + uv.y) * 190.0 + t * 0.7);
                c.rgb += smoothstep(0.55, 0.95, glint) * _Sparkle * water;
                half meadow = smoothstep(0.0, 0.12, still.g - max(still.r, still.b)) * _HeikesSchnee;
                half3 snow = lerp(half3(0.60, 0.71, 0.90), half3(0.94, 0.97, 1.0), smoothstep(0.12, 0.75, still.g));
                c.rgb = lerp(c.rgb, snow, meadow * 0.93);
                return c * input.color;
            }
            ENDHLSL
        }
    }

    Fallback "Universal Render Pipeline/2D/Sprite-Unlit-Default"
}
