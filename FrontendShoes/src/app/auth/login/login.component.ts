import { Component } from '@angular/core';
import { AuthService } from '../auth.service';  // Adjust path as needed
import { Router } from '@angular/router';

@Component({
  selector: 'app-login',
  templateUrl: './login.component.html',
  styleUrls: ['./login.component.css']  // optional
})
export class LoginComponent {
  username: string = '';
  password: string = '';
  error: string = '';

  constructor(private authService: AuthService, private router: Router) {}

  login(): void {
    this.error = ''; // reset error

    this.authService.login({ username: this.username, password: this.password }).subscribe({
      next: (res) => {
        // Save user info in local storage
        localStorage.setItem('user', JSON.stringify(res));

        // Redirect based on role
        if (res.role === 'admin') {
          this.router.navigate(['/dashboard']);
        } else {
          this.router.navigate(['/home']);
        }
      },
      error: (err) => {
        // Show error message
        this.error = err.error?.error || 'Login failed. Please try again.';
      }
    });
  }
}
