// Copyright DFT Games Studios. All Rights Reserved.

using UnrealBuildTool;

// Editor-only Automation Specs for YASSCore (rules) and YASS (assets and maps).
public class YASSTests : ModuleRules
{
	public YASSTests(ReadOnlyTargetRules Target) : base(Target)
	{
		PCHUsage = PCHUsageMode.UseExplicitOrSharedPCHs;
		PrivateDependencyModuleNames.AddRange(new string[] { "Core", "CoreUObject", "Engine", "YASSCore", "YASS" });
	}
}
