// Copyright DFT Games Studios. All Rights Reserved.

#include "Misc/AutomationTest.h"
#include "YassUnits.h"

#if WITH_DEV_AUTOMATION_TESTS

BEGIN_DEFINE_SPEC(FYassUnitsSpec, "YASS.Core.Units",
	EAutomationTestFlags::EditorContext | EAutomationTestFlags::ProductFilter)
END_DEFINE_SPEC(FYassUnitsSpec)

void FYassUnitsSpec::Define()
{
	Describe("ToCentimetres", [this]()
	{
		It("maps one unit to one metre (100 cm)", [this]()
		{
			TestEqual(TEXT("1 unit"), YASS::Units::ToCentimetres(1.0f), 100.0f);
		});
		It("maps the player's speed of 8 units/s to 800 cm/s", [this]()
		{
			TestEqual(TEXT("8 units"), YASS::Units::ToCentimetres(8.0f), 800.0f);
		});
		It("keeps zero and negative values", [this]()
		{
			TestEqual(TEXT("0 units"), YASS::Units::ToCentimetres(0.0f), 0.0f);
			TestEqual(TEXT("-5 units"), YASS::Units::ToCentimetres(-5.0f), -500.0f);
		});
		It("handles large values", [this]()
		{
			TestEqual(TEXT("1e6 units"), YASS::Units::ToCentimetres(1.0e6f), 1.0e8f);
		});
	});

	Describe("ToUnits", [this]()
	{
		It("maps 800 cm to 8 units", [this]()
		{
			TestEqual(TEXT("800 cm"), YASS::Units::ToUnits(800.0f), 8.0f);
		});
		It("is the inverse of ToCentimetres", [this]()
		{
			for (const float Value : { -12.5f, 0.0f, 0.55f, 10.0f, 23.5f })
			{
				TestEqual(FString::Printf(TEXT("round trip %f"), Value),
					YASS::Units::ToUnits(YASS::Units::ToCentimetres(Value)), Value, 1.0e-4f);
			}
		});
	});
}

#endif // WITH_DEV_AUTOMATION_TESTS
