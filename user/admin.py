from django.contrib import admin

from .models import ProductReview,Order,OrderItem,ContactMessage,WishlistItem

admin.site.register(ProductReview)
admin.site.register(Order)
admin.site.register(OrderItem)
admin.site.register(ContactMessage)
admin.site.register(WishlistItem)



