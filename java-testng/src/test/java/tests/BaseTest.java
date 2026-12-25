package tests;

import java.util.Map;
import org.openqa.selenium.WebDriver;
import org.openqa.selenium.chrome.ChromeDriver;
import org.openqa.selenium.chrome.ChromeOptions;
import org.testng.annotations.AfterMethod;
import org.testng.annotations.BeforeMethod;

/** Opens a new browser before every test and closes it after, so no test depends on another one. */
public abstract class BaseTest {
    protected static final String PASSWORD = "secret_sauce"; // public demo password, shown on the login page
    protected WebDriver driver;

    @BeforeMethod
    public void openBrowser() {
        ChromeOptions options = new ChromeOptions();
        if (!Boolean.getBoolean("headed")) { // mvn test -Dheaded=true shows the browser
            options.addArguments("--headless=new");
        }
        options.addArguments("--window-size=1366,900");
        // Without this, Chrome's "change your password" warning covers the page for the public demo password.
        options.setExperimentalOption("prefs", Map.of("profile.password_manager_leak_detection", false));
        driver = new ChromeDriver(options);
    }

    @AfterMethod(alwaysRun = true)
    public void closeBrowser() {
        if (driver != null) {
            driver.quit();
        }
    }
}
