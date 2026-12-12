from playwright.sync_api import Page, expect

URL = "https://demo.playwright.dev/todomvc/"


def test_add_todo(page: Page):
    page.goto(URL)                                         # open the app
    box = page.get_by_placeholder("What needs to be done?")
    box.fill("Buy milk")# type
    box.press("Enter")# submit
    box.fill("Buy condoms")
    box.press("Enter")# submit
    expect(page.get_by_test_id("todo-title")).to_have_text(["Buy milk","Buy condoms"])  # verify
    
def test_complete_todo(page: Page):
    page.goto(URL)
    box = page.get_by_placeholder("What needs to be done")
    box.fill("Buy milk")
    box.press("Enter")
    
    page.get_by_test_id("todo-item").filter(has_text="Buy milk").get_by_role("checkbox").check()
    
    box.fill("Buy condoms")
    box.press("Enter")
    
    page.get_by_test_id("todo-item").filter(has_text="Buy condoms").get_by_role("checkbox").check()
    
    expect(page.get_by_test_id("todo-count")).to_have_text("0 items left")