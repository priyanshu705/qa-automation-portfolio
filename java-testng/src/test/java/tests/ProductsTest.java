package tests;

import static org.testng.Assert.assertEquals;

import java.util.List;
import org.testng.annotations.BeforeMethod;
import org.testng.annotations.Test;
import pages.LoginPage;
import pages.ProductsPage;

public class ProductsTest extends BaseTest {
    private ProductsPage products;

    @BeforeMethod(dependsOnMethods = "openBrowser")
    public void logIn() {
        products = new LoginPage(driver).open().login("standard_user", PASSWORD);
    }

    @Test
    public void pricesAreSortedFromLowToHigh() {
        products.sortBy("lohi");
        List<Double> prices = products.prices();
        assertEquals(prices.size(), 6);
        assertEquals(prices, prices.stream().sorted().toList());
    }

    @Test
    public void cartBadgeCountsTheProducts() {
        products.addToCart("Sauce Labs Backpack");
        products.addToCart("Sauce Labs Bike Light");
        assertEquals(products.cartCount(), "2");
        products.removeFromCart("Sauce Labs Backpack");
        assertEquals(products.cartCount(), "1");
    }
}
