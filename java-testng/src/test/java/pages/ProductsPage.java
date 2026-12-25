package pages;

import java.util.List;
import org.openqa.selenium.By;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.support.ui.Select;

public class ProductsPage extends BasePage {
    private static final By TITLE = By.cssSelector("[data-test='title']");
    private static final By PRICES = By.cssSelector("[data-test='inventory-item-price']");
    private static final By SORT = By.cssSelector("[data-test='product-sort-container']");
    private static final By CART_BADGE = By.cssSelector("[data-test='shopping-cart-badge']");

    public ProductsPage(WebDriver driver) {
        super(driver);
    }

    public String title() {
        return find(TITLE).getText();
    }

    /** value: az, za, lohi (price low to high) or hilo. */
    public void sortBy(String value) {
        new Select(find(SORT)).selectByValue(value);
    }

    public List<Double> prices() {
        return findAll(PRICES).stream().map(e -> Double.parseDouble(e.getText().replace("$", ""))).toList();
    }

    public void addToCart(String product) {
        click(By.cssSelector("[data-test='add-to-cart-" + slug(product) + "']"));
    }

    public void removeFromCart(String product) {
        click(By.cssSelector("[data-test='remove-" + slug(product) + "']"));
    }

    public String cartCount() {
        return find(CART_BADGE).getText();
    }

    private static String slug(String product) {
        return product.toLowerCase().replace(" ", "-");
    }
}
