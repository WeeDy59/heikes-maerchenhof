// Sanftes Wiegen für Bäume, Büsche und Pflanzen: Unten bleibt alles fest, nach oben schwingt es weich mit.
Shader "Heikes Maerchenhof/StorybookWind"
{
    Properties
    {
        _MainTex ("Bild", 2D) = "white" {}
        [HideInInspector] _Color ("Tint", Color) = (1,1,1,1)
        _WindStrength ("Windstärke", Range(0, 0.2)) = 0.035
        _WindSpeed ("Windtempo", Range(0, 5)) = 1.3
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
                half _WindStrength;
                half _WindSpeed;
            CBUFFER_END

            // 1 = Winterzauber: Auf den Blättern liegt eine Haube aus Schnee.
            half _HeikesSchnee;

            Varyings StoryVertex(Attributes input)
            {
                UNITY_SKINNED_VERTEX_COMPUTE(input);
                SetUpSpriteInstanceProperties();
                input.positionOS = UnityFlipSprite(input.positionOS, unity_SpriteProps.xy);

                // Jede Pflanze bekommt über ihre Weltposition einen eigenen Takt.
                float3 origin = TransformObjectToWorld(float3(0, 0, 0));
                float height = saturate(input.positionOS.y * 0.6);
                float phase = origin.x * 1.7 + origin.y * 2.3;
                float sway = sin(_Time.y * _WindSpeed + phase) + 0.45 * sin(_Time.y * _WindSpeed * 2.3 + phase * 1.6);
                input.positionOS.x += sway * _WindStrength * height * height * 1.4;

                Varyings o = CommonUnlitVertex(input);
                o.color = input.color * _Color * unity_SpriteColor;
                return o;
            }

            half4 StoryFragment(Varyings input) : SV_Target
            {
                half4 c = CommonUnlitFragment(input, input.color);
                half leaf = smoothstep(0.02, 0.14, c.g - max(c.r, c.b)) * smoothstep(0.16, 0.5, c.g) * _HeikesSchnee;
                c.rgb = lerp(c.rgb, half3(0.92, 0.96, 1.0) * max(input.color.g, 0.35), leaf * 0.7);
                return c;
            }
            ENDHLSL
        }
    }

    Fallback "Universal Render Pipeline/2D/Sprite-Unlit-Default"
}
