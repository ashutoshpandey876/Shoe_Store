import { Component, OnInit } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Router } from '@angular/router';

@Component({
  selector: 'app-home',
  templateUrl: './home.component.html',
  styleUrls: ['./home.component.css']
})
export class HomeComponent implements OnInit {
  shoes: any[] = [];
  filteredShoes: any[] = [];
  searchTerm: string = '';

  constructor(private http: HttpClient, private router: Router) {}

  ngOnInit(): void {
    this.fetchShoes();
  }

  fetchShoes(): void {
    this.http.get<any[]>('http://localhost:5000/shoes').subscribe({
      next: (data) => {
        this.shoes = data;
        this.filteredShoes = data;
      },
      error: (err) => {
        console.error('Error fetching shoes:', err);
      }
    });
  }

  search(): void {
    const term = this.searchTerm.toLowerCase().trim();
    this.filteredShoes = this.shoes.filter(shoe =>
      shoe.brand.toLowerCase().includes(term)
    );
  }

  viewProduct(id: number): void {
    this.router.navigate(['/product', id]);
  }
}
