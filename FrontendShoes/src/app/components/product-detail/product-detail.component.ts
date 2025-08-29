import { Component, OnInit } from '@angular/core';
import { ActivatedRoute } from '@angular/router';
import { HttpClient } from '@angular/common/http';

@Component({
  selector: 'app-product-detail',
  templateUrl: './product-detail.component.html',
  styleUrls: ['./product-detail.component.css']
})
export class ProductDetailComponent implements OnInit {
  shoe: any = null;
  error: string = '';

  constructor(
    private route: ActivatedRoute,
    private http: HttpClient
  ) {}

  ngOnInit(): void {
    const id = this.route.snapshot.paramMap.get('id');
    if (id) {
      this.fetchShoe(+id);
    }
  }

  fetchShoe(id: number): void {
    this.http.get<any>(`http://localhost:5000/shoes/${id}`).subscribe({
      next: (data) => {
        this.shoe = data;
      },
      error: () => {
        this.error = 'Shoe not found.';
      }
    });
  }
}
