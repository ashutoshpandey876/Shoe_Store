import { Component, OnInit } from '@angular/core';
import { HttpClient } from '@angular/common/http';

@Component({
  selector: 'app-dashboard',
  templateUrl: './dashboard.component.html',
  styleUrls: ['./dashboard.component.css']
})
export class DashboardComponent implements OnInit {
  shoes: any[] = [];

  constructor(private http: HttpClient) {}

  ngOnInit(): void {
    this.fetchShoes();
  }

  fetchShoes(): void {
    this.http.get<any[]>('http://localhost:5000/shoes').subscribe({
      next: (data) => this.shoes = data,
      error: (err) => console.error('Error fetching shoes:', err)
    });
  }

  deleteShoe(id: number): void {
    if (!confirm('Are you sure you want to delete this shoe?')) return;

    this.http.delete(`http://localhost:5000/shoes/${id}`).subscribe({
      next: () => {
        this.shoes = this.shoes.filter(s => s.id !== id);
      },
      error: (err) => console.error('Delete failed:', err)
    });
  }
}
