package tests;

import static org.testng.Assert.assertEquals;

import org.testng.annotations.DataProvider;
import org.testng.annotations.Test;
import pages.LoginPage;

public class LoginTest extends BaseTest {

    @Test
    public void validUserSeesTheProducts() {
        assertEquals(new LoginPage(driver).open().login("standard_user", PASSWORD).title(), "Products");
    }

    @DataProvider
    public Object[][] refusedLogins() {
        return new Object[][] {
            {"locked_out_user", PASSWORD, "Epic sadface: Sorry, this user has been locked out."},
            {"standard_user", "wrong", "Epic sadface: Username and password do not match any user in this service"},
            {"", PASSWORD, "Epic sadface: Username is required"},
            {"standard_user", "", "Epic sadface: Password is required"},
        };
    }

    @Test(dataProvider = "refusedLogins")
    public void refusedLoginShowsTheReason(String username, String password, String error) {
        LoginPage page = new LoginPage(driver).open();
        page.login(username, password);
        assertEquals(page.errorMessage(), error);
    }
}
