// Copyright DFT Games Studios. All Rights Reserved.

using UnrealBuildTool;

public class YASSTarget : TargetRules
{
	public YASSTarget(TargetInfo Target) : base(Target)
	{
		Type = TargetType.Game;
		DefaultBuildSettings = BuildSettingsVersion.V8;
		IncludeOrderVersion = EngineIncludeOrderVersion.Unreal5_9;
		ExtraModuleNames.AddRange(new string[] { "YASSCore", "YASS" });
	}
}
