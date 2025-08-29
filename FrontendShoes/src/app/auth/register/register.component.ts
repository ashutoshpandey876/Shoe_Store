import { Component } from '@angular/core';
import { AuthService } from '../auth.service';  // Adjust path as needed
import { Router } from '@angular/router';

@Component({
  selector: 'app-register',
  templateUrl: './register.component.html',
  styleUrls: ['./register.component.css']  // optional
})
export class RegisterComponent {
  username: string = '';
  password: string = '';
  error: string = '';

  constructor(private authService: AuthService, private router: Router) {}

  register(): void {
    this.error = ''; // reset error

    this.authService.register({ username: this.username, password: this.password }).subscribe({
      next: (res) => {
        // Save user info in local storage
        localStorage.setItem('user', JSON.stringify(res));

        // Redirect to home after successful registration
        this.router.navigate(['/home']);
      },
      error: (err) => {
        // Show error message (e.g., username taken)
        this.error = err.error?.error || 'Registration failed. Please try again.';
      }
    });
  }
}
