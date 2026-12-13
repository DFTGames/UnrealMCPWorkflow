// Copyright DFT Games Studios. All Rights Reserved.

using UnrealBuildTool;

public class YASSEditorTarget : TargetRules
{
	public YASSEditorTarget(TargetInfo Target) : base(Target)
	{
		Type = TargetType.Editor;
		DefaultBuildSettings = BuildSettingsVersion.V8;
		IncludeOrderVersion = EngineIncludeOrderVersion.Unreal5_9;
		ExtraModuleNames.AddRange(new string[] { "YASSCore", "YASS", "YASSTests" });
	}
}
