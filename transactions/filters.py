import django_filters as filters
from transactions.models import Transaction

class TransactionFilter(filters.FilterSet):
    """
    Filter class for Transaction model.
    Allows filtering transactions based on category and category type.
    """
    category = filters.NumberFilter(field_name='category__id', lookup_expr='exact')

    category_type = filters.ChoiceFilter(
        field_name='category__type',
        choices=[
            ('income', 'Income'),
            ('expense', 'Expense')
        ]
    )
    min_amount = filters.NumberFilter(field_name='amount', lookup_expr='gte')
    max_amount = filters.NumberFilter(field_name='amount', lookup_expr='lte')
    start_date = filters.DateFilter(field_name='transaction_date', lookup_expr='gte')
    end_date = filters.DateFilter(field_name='transaction_date', lookup_expr='lte')

    class Meta:
        model = Transaction # specifies the model that this filter set is associated with, which is the Transaction model.
        fields = ['category', 'category_type', 'min_amount', 'max_amount', 'start_date', 'end_date'] # not needed but good for documentation purposes. we write when want drf auto generate filters for these fields.