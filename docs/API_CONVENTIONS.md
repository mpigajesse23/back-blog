# Conventions de Nommage des APIs - ACT Blog Backend (Wagtail)

## Vue d'ensemble
Ce document définit les conventions de nommage et la structure des APIs pour l'intégration entre le frontend Next.js et le backend Wagtail CMS du blog Africa Centred Technology (ACT).

## Base URL
```
Production: https://api.a-ct.ma/api/v1/
Development: http://localhost:8000/api/v1/
```

---

## 📋 Structure des Endpoints

### 1. Articles de Blog (Blog Posts)

#### Liste des articles
```
GET /api/v1/blog/posts/
```

**Query Parameters:**
- `page` (int): Numéro de page (défaut: 1)
- `limit` (int): Nombre d'articles par page (défaut: 10, max: 50)
- `category` (string): Filtrer par catégorie (ex: "IA", "E-commerce", "SIG", "Média")
- `tag` (string): Filtrer par tag
- `featured` (boolean): Afficher uniquement les articles mis en avant
- `author` (string): Filtrer par nom d'auteur
- `search` (string): Recherche dans titre et excerpt

**Exemple:**
```
GET /api/v1/blog/posts/?category=IA&featured=true&limit=6
```

**Réponse:**
```json
{
  "count": 25,
  "next": "https://api.a-ct.ma/api/v1/blog/posts/?page=2",
  "previous": null,
  "results": [
    {
      "id": 3,
      "title": "Système RAG Multi-sources: IA documentaire de nouvelle génération",
      "slug": "systeme-rag-multi-sources-ia-documentaire",
      "excerpt": "Comment nous avons connecté documents, audio, images et vidéo pour un assistant IA réellement multimodal.",
      "featured_image": "https://res.cloudinary.com/dbxlgjplu/image/upload/v1234567890/blog/systeme-rag-multi-sources.png",
      "author": {
        "id": 1,
        "name": "Équipe fondatrice ACT",
        "avatar": "https://res.cloudinary.com/dbxlgjplu/image/upload/v1234567890/authors/equipe-act.jpg",
        "bio": "Équipe fondatrice d'Africa Centred Technology"
      },
      "published_date": "2026-02-08T10:00:00Z",
      "read_time": 5,
      "category": {
        "id": 1,
        "name": "IA",
        "slug": "ia",
        "color": "#F39C12"
      },
      "tags": [
        {"id": 1, "name": "Réalisations", "slug": "realisations"},
        {"id": 2, "name": "IA", "slug": "ia"},
        {"id": 3, "name": "RAG", "slug": "rag"}
      ],
      "featured": true,
      "video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
      "views_count": 1250,
      "likes_count": 45,
      "created_at": "2026-02-08T08:00:00Z",
      "updated_at": "2026-02-08T10:00:00Z"
    }
  ]
}
```

---

#### Détail d'un article
```
GET /api/v1/blog/posts/{slug}/
```

**Exemple:**
```
GET /api/v1/blog/posts/systeme-rag-multi-sources-ia-documentaire/
```

**Réponse:**
```json
{
  "id": 3,
  "title": "Système RAG Multi-sources: IA documentaire de nouvelle génération",
  "slug": "systeme-rag-multi-sources-ia-documentaire",
  "excerpt": "Comment nous avons connecté documents, audio, images et vidéo pour un assistant IA réellement multimodal.",
  "content": "<p>Contenu complet de l'article en HTML...</p>",
  "featured_image": "https://res.cloudinary.com/dbxlgjplu/image/upload/v1234567890/blog/systeme-rag-multi-sources.png",
  "author": {
    "id": 1,
    "name": "Équipe fondatrice ACT",
    "avatar": "https://res.cloudinary.com/dbxlgjplu/image/upload/v1234567890/authors/equipe-act.jpg",
    "bio": "Équipe fondatrice d'Africa Centred Technology",
    "linkedin": "https://linkedin.com/company/act"
  },
  "published_date": "2026-02-08T10:00:00Z",
  "read_time": 5,
  "category": {
    "id": 1,
    "name": "IA",
    "slug": "ia",
    "color": "#F39C12",
    "description": "Intelligence Artificielle et Machine Learning"
  },
  "tags": [
    {"id": 1, "name": "Réalisations", "slug": "realisations"},
    {"id": 2, "name": "IA", "slug": "ia"},
    {"id": 3, "name": "RAG", "slug": "rag"}
  ],
  "featured": true,
  "video_url": "https://www.youtube.com/watch?v=dQw4w9WgXcQ",
  "gallery_images": [
    {
      "id": 1,
      "image": "https://res.cloudinary.com/dbxlgjplu/image/upload/v1234567890/blog/gallery/img1.jpg",
      "caption": "Interface du système RAG",
      "order": 1
    }
  ],
  "related_posts": [
    {
      "id": 7,
      "title": "Intelligence Artificielle et Agriculture",
      "slug": "ia-agriculture-revolution-verte-africaine",
      "excerpt": "L'IA au service des agriculteurs africains...",
      "featured_image": "https://res.cloudinary.com/dbxlgjplu/...",
      "category": "IA",
      "published_date": "2026-01-05T10:00:00Z"
    }
  ],
  "views_count": 1250,
  "likes_count": 45,
  "meta_title": "Système RAG Multi-sources - ACT Blog",
  "meta_description": "Découvrez notre système d'IA documentaire de nouvelle génération...",
  "created_at": "2026-02-08T08:00:00Z",
  "updated_at": "2026-02-08T10:00:00Z"
}
```

---

### 2. Catégories

#### Liste des catégories
```
GET /api/v1/blog/categories/
```

**Réponse:**
```json
{
  "count": 9,
  "results": [
    {
      "id": 1,
      "name": "IA",
      "slug": "ia",
      "description": "Intelligence Artificielle et Machine Learning",
      "color": "#F39C12",
      "icon": "brain",
      "posts_count": 12,
      "order": 1
    },
    {
      "id": 2,
      "name": "E-commerce",
      "slug": "e-commerce",
      "description": "Solutions de commerce électronique",
      "color": "#D35400",
      "icon": "shopping-cart",
      "posts_count": 8,
      "order": 2
    }
  ]
}
```

---

### 3. Tags (Étiquettes)

#### Liste des tags
```
GET /api/v1/blog/tags/
```

**Query Parameters:**
- `popular` (boolean): Afficher uniquement les tags populaires

**Réponse:**
```json
{
  "count": 50,
  "results": [
    {
      "id": 1,
      "name": "Réalisations",
      "slug": "realisations",
      "posts_count": 25,
      "is_popular": true
    },
    {
      "id": 2,
      "name": "IA",
      "slug": "ia",
      "posts_count": 18,
      "is_popular": true
    }
  ]
}
```

---

### 4. Auteurs

#### Liste des auteurs
```
GET /api/v1/blog/authors/
```

**Réponse:**
```json
{
  "count": 5,
  "results": [
    {
      "id": 1,
      "name": "SOHIAB BAROUD",
      "slug": "sohiab-baroud",
      "avatar": "https://res.cloudinary.com/dbxlgjplu/image/upload/v1234567890/authors/sohiab.png",
      "bio": "Fondateur & CEO d'Africa Centred Technology",
      "role": "Fondateur & CEO",
      "linkedin": "https://linkedin.com/in/sohiab-baroud",
      "twitter": "https://twitter.com/sohiabbaroud",
      "posts_count": 15,
      "is_founder": true
    }
  ]
}
```

#### Détail d'un auteur
```
GET /api/v1/blog/authors/{slug}/
```

---

### 5. Newsletter

#### Inscription newsletter
```
POST /api/v1/blog/newsletter/subscribe/
```

**Request Body:**
```json
{
  "email": "user@example.com",
  "first_name": "Jean",
  "last_name": "Dupont"
}
```

**Réponse:**
```json
{
  "success": true,
  "message": "Merci ! Vous êtes maintenant inscrit à notre newsletter.",
  "email": "user@example.com"
}
```

---

### 6. Recherche

#### Recherche globale
```
GET /api/v1/blog/search/
```

**Query Parameters:**
- `q` (string, required): Terme de recherche
- `limit` (int): Nombre de résultats (défaut: 20)

**Exemple:**
```
GET /api/v1/blog/search/?q=intelligence%20artificielle&limit=10
```

**Réponse:**
```json
{
  "query": "intelligence artificielle",
  "count": 15,
  "results": [
    {
      "id": 3,
      "title": "Système RAG Multi-sources: IA documentaire",
      "slug": "systeme-rag-multi-sources-ia-documentaire",
      "excerpt": "...",
      "featured_image": "...",
      "category": "IA",
      "published_date": "2026-02-08T10:00:00Z",
      "relevance_score": 0.95
    }
  ]
}
```

---

### 7. Statistiques

#### Stats d'un article
```
POST /api/v1/blog/posts/{slug}/stats/
```

**Request Body:**
```json
{
  "action": "view" | "like" | "share"
}
```

**Réponse:**
```json
{
  "success": true,
  "views_count": 1251,
  "likes_count": 45,
  "shares_count": 12
}
```

---

## 📦 Modèles de Données

### BlogPost (Article)
```typescript
interface BlogPost {
  id: number;
  title: string;
  slug: string;
  excerpt: string;
  content?: string; // HTML content (seulement dans détail)
  featured_image: string; // Cloudinary URL
  author: Author;
  published_date: string; // ISO 8601
  read_time: number; // minutes
  category: Category;
  tags: Tag[];
  featured: boolean;
  video_url?: string; // YouTube URL
  gallery_images?: GalleryImage[];
  related_posts?: BlogPost[];
  views_count: number;
  likes_count: number;
  meta_title?: string;
  meta_description?: string;
  created_at: string;
  updated_at: string;
}
```

### Author (Auteur)
```typescript
interface Author {
  id: number;
  name: string;
  slug: string;
  avatar: string; // Cloudinary URL
  bio: string;
  role?: string;
  linkedin?: string;
  twitter?: string;
  posts_count?: number;
  is_founder?: boolean;
}
```

### Category (Catégorie)
```typescript
interface Category {
  id: number;
  name: string;
  slug: string;
  description?: string;
  color: string; // Hex color
  icon?: string;
  posts_count?: number;
  order?: number;
}
```

### Tag (Étiquette)
```typescript
interface Tag {
  id: number;
  name: string;
  slug: string;
  posts_count?: number;
  is_popular?: boolean;
}
```

### GalleryImage
```typescript
interface GalleryImage {
  id: number;
  image: string; // Cloudinary URL
  caption: string;
  order: number;
}
```

---

## 🎨 Catégories Standards

| Nom | Slug | Couleur | Icon |
|-----|------|---------|------|
| IA | ia | #F39C12 | brain |
| E-commerce | e-commerce | #D35400 | shopping-cart |
| SIG | sig | #1B3022 | map |
| Média | media | #C0392B | video |
| FinTech | fintech | #27AE60 | dollar-sign |
| Innovation | innovation | #3498DB | lightbulb |
| Sécurité | securite | #E74C3C | shield |
| Startups | startups | #9B59B6 | rocket |
| Réalisations | realisations | #16A085 | award |

---

## 🔐 Authentification

Les endpoints publics (lecture) ne nécessitent pas d'authentification.

Pour les endpoints d'administration (Wagtail Admin), utiliser:
```
Authorization: Token {api_token}
```

---

## ⚡ Pagination

Toutes les listes utilisent la pagination cursor-based:

```json
{
  "count": 100,
  "next": "https://api.a-ct.ma/api/v1/blog/posts/?page=2",
  "previous": null,
  "results": [...]
}
```

---

## 🎯 Codes de Statut HTTP

| Code | Signification |
|------|---------------|
| 200 | OK - Requête réussie |
| 201 | Created - Ressource créée |
| 400 | Bad Request - Paramètres invalides |
| 404 | Not Found - Ressource non trouvée |
| 500 | Server Error - Erreur serveur |

---

## 📝 Notes d'Implémentation

### Images (Cloudinary)
- Cloud name: `dbxlgjplu`
- Toutes les images sont stockées sur Cloudinary
- Format URL: `https://res.cloudinary.com/dbxlgjplu/image/upload/v{version}/{path}`
- Transformations disponibles (ajuster dans URL):
  - Resize: `/w_800,h_600,c_fill/`
  - Quality: `/q_auto:good/`
  - Format: `/f_auto/`

### Vidéos (YouTube)
- Stocker uniquement l'URL YouTube complète
- Format: `https://www.youtube.com/watch?v={video_id}`
- Le frontend extraira l'ID pour l'embed

### Slug
- Généré automatiquement depuis le titre
- Format: lowercase, sans accents, tirets pour espaces
- Exemple: "Système RAG Multi-sources" → "systeme-rag-multi-sources"

### Read Time
- Calculé automatiquement (200 mots/minute)
- Arrondi à la minute supérieure

---

## 🚀 Versioning

Version actuelle: **v1**

Toutes les URLs incluent `/api/v1/` pour permettre les futures évolutions.

---

**Dernière mise à jour:** 17 février 2026  
**Responsable:** Africa Centred Technology (ACT)
