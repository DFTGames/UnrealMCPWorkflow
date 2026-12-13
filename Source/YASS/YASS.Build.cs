// Copyright DFT Games Studios. All Rights Reserved.

using UnrealBuildTool;

// The game module: actors, components, data assets, subsystems and the C++ bases Blueprints extend.
public class YASS : ModuleRules
{
	public YASS(ReadOnlyTargetRules Target) : base(Target)
	{
		PCHUsage = PCHUsageMode.UseExplicitOrSharedPCHs;
		PublicDependencyModuleNames.AddRange(new string[]
		{
			"Core", "CoreUObject", "Engine", "InputCore", "EnhancedInput", "YASSCore"
		});
		PrivateDependencyModuleNames.AddRange(new string[] { "UMG", "Slate", "SlateCore", "CommonUI", "Niagara" });
	}
}
