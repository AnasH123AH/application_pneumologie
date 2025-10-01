### Fiche de Description du Projet : "Anass"

**1. Vue d'ensemble**

*   **Nom du projet :** Anass
*   **Type :** Application web de gestion hospitalière
*   **Technologie principale :** Framework Django (Python)
*   **Base de données :** MySQL

**2. Objectif**

Le projet "Anass" est un système d'information hospitalier conçu pour numériser et centraliser la gestion des activités d'un établissement de santé. Il vise à optimiser les processus liés à la gestion des patients, des hospitalisations, des consultations cliniques et de l'administration générale.

**3. Architecture et Modules**

L'application est construite sur une architecture modulaire, où chaque module correspond à une application Django distincte, assurant une bonne séparation des responsabilités.

*   **`patients`**
    *   **Rôle :** Gestion du dossier patient.
    *   **Fonctionnalités :** Création, recherche, modification et consultation des informations administratives et médicales des patients.

*   **`hospitalisation`**
    *   **Rôle :** Gestion complète des séjours hospitaliers.
    *   **Fonctionnalités :** Administration des admissions, gestion des lits et des chambres, suivi des hospitalisations en cours, et gestion des sorties.

*   **`modules_cliniques`**
    *   **Rôle :** Regroupe les fonctionnalités médicales et de consultation.
    *   **Fonctionnalités probables :** Prise de rendez-vous, gestion des consultations, historique des visites, prescriptions.

*   **`administration`**
    *   **Rôle :** Module central pour la gestion et la supervision.
    *   **Fonctionnalités :** Fournit le tableau de bord principal (`main_dashboard`), la gestion des utilisateurs, des droits d'accès et potentiellement des paramètres globaux de l'application.

*   **`recherche`**
    *   **Rôle :** Offre des fonctionnalités de recherche transversale.
    *   **Fonctionnalités :** Permet de rechercher des informations à travers les différents modules (patients, hospitalisations, etc.).

**4. Structure Technique**

*   **Configuration :** Le projet utilise une configuration Django standard avec un fichier `settings.py` central et un routage d'URL principal (`urls.py`) qui délègue à chaque application.
*   **Templates :** L'interface utilisateur est rendue via des templates Django. Un répertoire central `templates/` est utilisé pour les gabarits de base (ex: `base.html`), et chaque application possède ses propres templates spécifiques. Le design est basé sur le framework **Bootstrap**.
*   **URL :** La navigation est organisée par préfixes clairs :
    *   `/` : Tableau de bord principal
    *   `/patients/`
    *   `/hospitalisation/`
    *   `/cliniques/`
    *   `/administration/`
    *   `/recherche/`
