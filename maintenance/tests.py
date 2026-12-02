from django.test import TestCase
from django.urls import reverse
from .models import MaintenanceTask, MaintenanceHistory
from .forms import MaintenanceTaskForm
from accounts.models import CustomUser


class MaintenanceTaskTests(TestCase):

    def setUp(self):
        self.user = CustomUser.objects.create_user(
            username='homeuser',
            email='home@example.com',
            password='SafePass123!',
            full_name='Home User'
        )

        self.other_user = CustomUser.objects.create_user(
            username='otheruser',
            email='other@example.com',
            password='SafePass123!',
            full_name='Other User'
        )

        self.admin = CustomUser.objects.create_user(
            username='siteadmin',
            email='admin@example.com',
            password='SafePass123!',
            full_name='Site Admin',
            role=CustomUser.Role.ADMIN
        )

        self.task = MaintenanceTask.objects.create(
            user=self.user,
            task_name='Clean Kitchen',
            description='Clean the kitchen floor',
            category='Cleaning',
            due_date='2026-12-10'
        )

    def test_valid_task_form(self):
        form = MaintenanceTaskForm(data={
            'task_name': 'Clean Bedroom',
            'description': 'Clean the bedroom',
            'category': 'Cleaning',
            'due_date': '2026-12-15'
        })

        self.assertTrue(form.is_valid())

    def test_task_name_is_required(self):
        form = MaintenanceTaskForm(data={
            'task_name': '',
            'description': '',
            'category': 'Cleaning',
            'due_date': '2026-12-15'
        })

        self.assertFalse(form.is_valid())
        self.assertIn('task_name', form.errors)

    def test_category_is_required(self):
        form = MaintenanceTaskForm(data={
            'task_name': 'Clean Bedroom',
            'description': '',
            'category': '',
            'due_date': '2026-12-15'
        })

        self.assertFalse(form.is_valid())
        self.assertIn('category', form.errors)

    def test_due_date_is_required(self):
        form = MaintenanceTaskForm(data={
            'task_name': 'Clean Bedroom',
            'description': '',
            'category': 'Cleaning',
            'due_date': ''
        })

        self.assertFalse(form.is_valid())
        self.assertIn('due_date', form.errors)

    def test_create_task_assigns_logged_in_user(self):
        self.client.login(username='homeuser', password='SafePass123!')

        response = self.client.post(
            reverse('maintenance:task_create'),
            {
                'task_name': 'Repair Faucet',
                'description': 'Fix leaking faucet',
                'category': 'Repair',
                'due_date': '2026-12-20'
            }
        )

        self.assertRedirects(
            response,
            reverse('maintenance:task_list')
        )

        task = MaintenanceTask.objects.get(task_name='Repair Faucet')
        self.assertEqual(task.user, self.user)

    def test_task_list_requires_login(self):
        response = self.client.get(
            reverse('maintenance:task_list')
        )

        self.assertRedirects(
            response,
            f'{reverse("accounts:login")}?next={reverse("maintenance:task_list")}'
        )

    def test_user_can_view_own_task(self):
        self.client.login(username='homeuser', password='SafePass123!')

        response = self.client.get(
            reverse('maintenance:task_detail', args=[self.task.pk])
        )

        self.assertEqual(response.status_code, 200)

    def test_user_cannot_view_another_users_task(self):
        self.client.login(username='otheruser', password='SafePass123!')

        response = self.client.get(
            reverse('maintenance:task_detail', args=[self.task.pk])
        )

        self.assertEqual(response.status_code, 404)

    def test_user_cannot_update_another_users_task(self):
        self.client.login(username='otheruser', password='SafePass123!')

        response = self.client.post(
            reverse('maintenance:task_update', args=[self.task.pk]),
            {
                'task_name': 'Changed Task',
                'description': 'Unauthorized change',
                'category': 'Repair',
                'due_date': '2026-12-20'
            }
        )

        self.assertEqual(response.status_code, 404)

        self.task.refresh_from_db()
        self.assertEqual(self.task.task_name, 'Clean Kitchen')

    def test_user_cannot_delete_another_users_task(self):
        self.client.login(username='otheruser', password='SafePass123!')

        response = self.client.post(
            reverse('maintenance:task_delete', args=[self.task.pk])
        )

        self.assertEqual(response.status_code, 404)
        self.assertTrue(
            MaintenanceTask.objects.filter(pk=self.task.pk).exists()
        )

    def test_invalid_task_id_returns_404(self):
        self.client.login(username='homeuser', password='SafePass123!')

        response = self.client.get(
            reverse('maintenance:task_detail', args=[999999])
        )

        self.assertEqual(response.status_code, 404)

    def test_admin_cannot_access_maintenance_tasks(self):
        self.client.login(username='siteadmin', password='SafePass123!')

        response = self.client.get(
            reverse('maintenance:task_list')
        )

        self.assertEqual(response.status_code, 403)

    def test_complete_task_creates_history(self):
        self.client.login(username='homeuser', password='SafePass123!')

        response = self.client.post(
            reverse('maintenance:task_complete', args=[self.task.pk]),
            {'notes': 'Kitchen cleaning completed.'}
        )

        self.assertRedirects(
            response,
            reverse('maintenance:task_detail', args=[self.task.pk])
        )

        self.task.refresh_from_db()

        self.assertEqual(
            self.task.status,
            MaintenanceTask.Status.COMPLETED
        )

        self.assertTrue(
            MaintenanceHistory.objects.filter(task=self.task).exists()
        )

        history = MaintenanceHistory.objects.get(task=self.task)

        self.assertEqual(
            history.notes,
            'Kitchen cleaning completed.'
        )

    def test_complete_task_rejects_get_request(self):
        self.client.login(username='homeuser', password='SafePass123!')

        response = self.client.get(
            reverse('maintenance:task_complete', args=[self.task.pk])
        )

        self.assertEqual(response.status_code, 405)
