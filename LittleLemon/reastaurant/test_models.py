from django.test import TestCase
from .models import MenuItem

class MenuModelTest(TestCase):

    def test_create_item(self):
        item = MenuItem.objects.create(
            name="Pizza",
            price=200,
            description="Test"
        )
        self.assertEqual(item.name, "Pizza")