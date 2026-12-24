// Feenschimmer: ein weicher Lichtstreifen wandert über reife Zauberpflanzen und Besonderes.
Shader "Heikes Maerchenhof/FairyShimmer"
{
    Properties
    {
        _MainTex ("Bild", 2D) = "white" {}
        [HideInInspector] _Color ("Tint", Color) = (1,1,1,1)
        _ShimmerColor ("Schimmerfarbe", Color) = (1, 0.93, 0.68, 1)
        _ShimmerSpeed ("Tempo", Range(0, 3)) = 0.55
        _ShimmerStrength ("Stärke", Range(0, 1)) = 0.45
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
                half4 _ShimmerColor;
                half _ShimmerSpeed;
                half _ShimmerStrength;
            CBUFFER_END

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
                half4 c = CommonUnlitFragment(input, input.color);
                float d = frac((input.positionCS.x + input.positionCS.y) / 420.0 - _Time.y * _ShimmerSpeed * 0.5);
                half streak = smoothstep(0.0, 0.12, d) * (1.0 - smoothstep(0.12, 0.30, d));
                half pulse = 0.5 + 0.5 * sin(_Time.y * 2.1);
                c.rgb += _ShimmerColor.rgb * (streak * _ShimmerStrength + pulse * 0.06) * c.a;
                return c;
            }
            ENDHLSL
        }
    }

    Fallback "Universal Render Pipeline/2D/Sprite-Unlit-Default"
}
