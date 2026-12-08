
from django.shortcuts import render, get_object_or_404
from django.core.mail import send_mail
from django.conf import settings
from .models import Car, Enquiry
from .forms import EnquiryForm, TestDriveForm


def home(request):

    featured_cars = Car.objects.filter(
        is_sold=False
    )[:6]

    return render(
        request,
        'cars/home.html',
        {
            'featured_cars': featured_cars
        }
    )



def car_list(request):
    cars = Car.objects.filter(is_sold=False)

    # Filter by manufacturer
    selected_make = request.GET.get('make', '')
    if selected_make:
        cars = cars.filter(make__iexact=selected_make)

    # Filter by category
    selected_category = request.GET.get('category', '')
    if selected_category:
        cars = cars.filter(category=selected_category)

    # Filter by minimum price
    min_price = request.GET.get('min_price', '')
    if min_price:
        try:
            cars = cars.filter(price__gte=float(min_price))
        except ValueError:
            min_price = ''

    # Filter by maximum price
    max_price = request.GET.get('max_price', '')
    if max_price:
        try:
            cars = cars.filter(price__lte=float(max_price))
        except ValueError:
            max_price = ''

    # Sort by price
    sort = request.GET.get('sort', '')
    if sort == 'low':
        cars = cars.order_by('price')
    elif sort == 'high':
        cars = cars.order_by('-price')

    makes = Car.objects.filter(is_sold=False).values_list(
        'make', flat=True
    ).distinct().order_by('make')

    categories = Car.CATEGORY_CHOICES

    context = {
        'cars': cars,
        'makes': makes,
        'categories': categories,
        'selected_make': selected_make,
        'selected_category': selected_category,
        'min_price': min_price,
        'max_price': max_price,
        'selected_sort': sort,
    }

    return render(request, 'cars/car_list.html', context)



def car_detail(request, pk):

    car = get_object_or_404(
        Car,
        pk=pk
    )

    return render(
        request,
        'cars/car_detail.html',
        {
            'car': car
        }
    )

def enquiry(request):

    initial_data = {}

    # Check whether the enquiry is about a specific car
    car_id = request.GET.get('car')

    if car_id:
        car = get_object_or_404(Car, pk=car_id)
        initial_data['subject'] = (
            f"Enquiry about {car.make} {car.model}"
        )

    if request.method == 'POST':

        form = EnquiryForm(request.POST)

        if form.is_valid():

            enquiry_data = form.save()

            # Prepare the email
            email_subject = f"Website Enquiry: {enquiry_data.subject}"

            email_message = (
                f"Name: {enquiry_data.name}\n"
                f"Email: {enquiry_data.email}\n"
                f"Subject: {enquiry_data.subject}\n\n"
                f"Message:\n{enquiry_data.message}"
            )

            # Send email notification
            send_mail(
                email_subject,
                email_message,
                settings.DEFAULT_FROM_EMAIL,
                [settings.DEALERSHIP_EMAIL],
                fail_silently=False,
            )

            return render(
                request,
                'cars/enquiry_success.html'
            )

    else:
        form = EnquiryForm(initial=initial_data)

    return render(
        request,
        'cars/enquiry.html',
        {'form': form}
    )

def book_test_drive(request, pk):

    # Find the selected car.
    # Customers cannot book a car that has been sold.
    car = get_object_or_404(
        Car,
        pk=pk,
        is_sold=False
    )

    if request.method == 'POST':

        form = TestDriveForm(request.POST)

        if form.is_valid():

            booking = form.save(commit=False)

            # Connect the booking to the selected car.
            booking.car = car

            booking.save()

            return render(
                request,
                'cars/test_drive_success.html',
                {'car': car}
            )

    else:
        form = TestDriveForm()

    context = {
        'form': form,
        'car': car,
    }

    return render(
        request,
        'cars/book_test_drive.html',
        context
    )

# About Us Page
def about(request):
    return render(request, 'cars/about.html')


# Contact Us Page
def contact(request):
    return render(request, 'cars/contact.html')
