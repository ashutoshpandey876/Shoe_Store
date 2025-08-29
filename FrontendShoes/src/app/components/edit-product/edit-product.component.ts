import { Component, OnInit } from '@angular/core';
import { ActivatedRoute, Router } from '@angular/router';
import { HttpClient } from '@angular/common/http';

@Component({
  selector: 'app-edit-product',
  templateUrl: './edit-product.component.html',
  styleUrls: ['./edit-product.component.css']
})
export class EditProductComponent implements OnInit {
  shoeId: number = 0;

  brand: string = '';
  category: string = '';
  price: number = 0;
  gender: string = '';
  imageURL: string = '';
  sizes: { size: number; quantity: number }[] = [];

  error: string = '';
  success: string = '';

  constructor(
    private route: ActivatedRoute,
    private http: HttpClient,
    private router: Router
  ) {}

  ngOnInit(): void {
    this.shoeId = Number(this.route.snapshot.paramMap.get('id'));
    this.fetchShoe();
  }

  fetchShoe(): void {
    this.http.get<any>(`http://localhost:5000/shoes/${this.shoeId}`).subscribe({
      next: (res) => {
        this.brand = res.brand;
        this.category = res.category;
        this.price = res.price;
        this.gender = res.gender;
        this.imageURL = res.imageURL;
        this.sizes = res.sizes || [];
      },
      error: (err) => {
        this.error = 'Failed to load product.';
      }
    });
  }

  addSize(): void {
    this.sizes.push({ size: 0, quantity: 0 });
  }

  removeSize(index: number): void {
    this.sizes.splice(index, 1);
  }

  updateProduct(): void {
    const updatedProduct = {
      brand: this.brand,
      category: this.category,
      price: this.price,
      gender: this.gender,
      imageURL: this.imageURL,
      sizes: this.sizes
    };

    this.http.put(`http://localhost:5000/shoes/${this.shoeId}`, updatedProduct).subscribe({
      next: () => {
        this.success = 'Product updated successfully!';
        this.router.navigate(['/dashboard']);
      },
      error: () => {
        this.error = 'Failed to update product.';
      }
    });
  }
}
