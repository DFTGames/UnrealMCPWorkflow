// Copyright DFT Games Studios. All Rights Reserved.

using UnrealBuildTool;

// The rules module: engine-free by design (Core only, no Engine, no UObject).
// See YASS-2026/08 Technical/Technical Design.md, "Modules".
public class YASSCore : ModuleRules
{
	public YASSCore(ReadOnlyTargetRules Target) : base(Target)
	{
		PCHUsage = PCHUsageMode.UseExplicitOrSharedPCHs;
		PublicDependencyModuleNames.Add("Core");
	}
}
