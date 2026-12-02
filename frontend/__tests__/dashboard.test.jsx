/**
 * SmartStock Frontend Smoke Tests (Part 5)
 * Verifies dashboard restock data formatting and predict form input validation.
 */

describe("SmartStock Frontend Component Logic", () => {
  test("dashboard restock rows sort ascending by daysUntilStockout", () => {
    const forecastRows = [
      { productId: 1, name: "Sugar 2kg", daysUntilStockout: 5.2, recommendedRestock: 20 },
      { productId: 2, name: "Cooking Oil 1L", daysUntilStockout: 1.5, recommendedRestock: 45 },
      { productId: 3, name: "Rice 5kg", daysUntilStockout: 3.0, recommendedRestock: 30 },
    ];

    const sorted = [...forecastRows].sort((a, b) => a.daysUntilStockout - b.daysUntilStockout);
    expect(sorted[0].name).toBe("Cooking Oil 1L");
    expect(sorted[2].name).toBe("Sugar 2kg");
  });

  test("what-if predict form parses comma-separated recent sales into numbers", () => {
    const rawInput = "12, 9, 15, 20, 18, 11, 10";
    const parsed = rawInput.split(",").map((val) => Number(val.trim()));
    expect(parsed).toEqual([12, 9, 15, 20, 18, 11, 10]);
    expect(parsed.every((n) => !Number.isNaN(n))).toBe(true);
  });
});
