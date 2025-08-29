import { Component } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Router } from '@angular/router';

@Component({
  selector: 'app-add-product',
  templateUrl: './add-product.component.html',
  styleUrls: ['./add-product.component.css']
})
export class AddProductComponent {
  brand: string = '';
  category: string = '';
  price: number = 0;
  gender: string = '';
  imageURL: string = '';
  sizes: { size: number; quantity: number }[] = [];

  error: string = '';
  success: string = '';

  constructor(private http: HttpClient, private router: Router) {}

  addSize(): void {
    this.sizes.push({ size: 0, quantity: 0 });
  }

  removeSize(index: number): void {
    this.sizes.splice(index, 1);
  }

  submit(): void {
    const newProduct = {
      brand: this.brand,
      category: this.category,
      price: this.price,
      gender: this.gender,
      imageURL: this.imageURL,
      sizes: this.sizes
    };

    this.http.post('http://localhost:5000/shoes', newProduct).subscribe({
      next: () => {
        this.success = 'Product added successfully!';
        this.router.navigate(['/dashboard']);
      },
      error: (err) => {
        this.error = err.error?.error || 'Failed to add product.';
      }
    });
  }
}
