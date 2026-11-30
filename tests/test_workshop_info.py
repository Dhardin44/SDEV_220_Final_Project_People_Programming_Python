from workshop_app.models.workshop import Workshop
from workshop_app.ui.browse_tab import format_browse_details

def test_materials_and_instructor_display():
    workshop = Workshop(
        workshop_id=1,
        title="Intro to Wood Carving",
        category="Woodworking",
        price=77.0,
        description="Learn basic carving practices form an expert",
        store_materials=["Lathe", "Chisels", "Sandpaper", "Safety glasses"],
        customer_materials=["Notebook", "PPE (Other)"],
        instructor_name="Mike Ditka",
        instructor_email="bearsfan420@example.com",
    )

    output = workshop.format_materials_and_instructor()
    assert "Lathe, Chisels, Sandpaper, Safety glasses" in output
    assert "Notebook, PPE (Other)" in output
    assert "Mike Ditka" in output
    assert "bearsfan420@example.com" in output

def test_browse_details_includes_workshop_and_instructor():
    workshop = Workshop(
        workshop_id=2,
        title="Sourdough Baking",
        category="Culinary",
        price=45.0,
        description="Storage, care, shaping and baking.",
        store_materials=["Flour", "Banneton baskets"],
        customer_materials=["Apron"],
        instructor_name="Margaret Winthorpe",
        instructor_email="mwinthorpe88@example.com",
    )

    details = format_browse_details(workshop)
    assert "Sourdough Baking" in details
    assert "Flour, Banneton baskets" in details
    assert "Apron" in details
    assert "Margaret Winthorpe (mwinthorpe88@example.com)" in details
