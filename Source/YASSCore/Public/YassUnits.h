// Copyright DFT Games Studios. All Rights Reserved.

#pragma once

// The one place the GDD's units become Unreal units. One unit is one metre (100 cm); every distance and speed
// in the GDD is written in units (YASS-2026/08 Technical/Technical Design.md, "Units and axes").
namespace YASS::Units
{
	inline constexpr float CentimetresPerUnit = 100.0f;

	constexpr float ToCentimetres(const float Units) { return Units * CentimetresPerUnit; }

	constexpr float ToUnits(const float Centimetres) { return Centimetres / CentimetresPerUnit; }
}
