import tableauserverclient as TSC
import pantab
import pandas as pd
import os
from tableauserverclient import ServerResponseError
from config import (
    DATA_FILE_PATH, 
    HYPER_FILE_PATH, 
    TABLEAU_SERVER, 
    TABLEAU_SITE_ID, 
    TABLEAU_TOKEN_NAME, 
    TABLEAU_TOKEN_VALUE, 
    TABLEAU_PROJECT_NAME
)

# --- YE RAHA WO MISSING FUNCTION ---
def publish_to_tableau():
    """Converts CSV to Hyper and publishes to Tableau Cloud."""
    print("🔄 Starting Tableau Update Process...")
    
    try:
        # 1. Convert CSV to Hyper
        if not os.path.exists(DATA_FILE_PATH):
            print("❌ Data file not found.")
            return

        df = pd.read_csv(DATA_FILE_PATH)
        
        # Hyper file convert karna
        pantab.frame_to_hyper(df, HYPER_FILE_PATH, table="Extract")
        print(f"✅ Converted {DATA_FILE_PATH} to {HYPER_FILE_PATH}")

        # 2. Authenticate with Tableau
        tableau_auth = TSC.PersonalAccessTokenAuth(
            token_name=TABLEAU_TOKEN_NAME, 
            personal_access_token=TABLEAU_TOKEN_VALUE, 
            site_id=TABLEAU_SITE_ID
        )
        server = TSC.Server(TABLEAU_SERVER, use_server_version=True)

        with server.auth.sign_in(tableau_auth):
            print("✅ Signed in to Tableau Server.")
            
            # 3. Find Project ID
            all_projects, _ = server.projects.get()
            project_id = None
            for project in all_projects:
                if project.name == TABLEAU_PROJECT_NAME:
                    project_id = project.id
                    break
            
            if not project_id:
                # Agar project na mile to Default use karein
                project_id = all_projects[0].id
                print(f"⚠️ Project '{TABLEAU_PROJECT_NAME}' not found. Using 'Default'.")

            # 4. Publish Data Source
            print(f"🚀 Publishing to Project ID: {project_id}...")
            
            # Create a datasource item
            new_datasource = TSC.DatasourceItem(project_id)
            
            # Publish (Overwrite mode)
            new_datasource = server.datasources.publish(
                new_datasource, 
                HYPER_FILE_PATH, 
                'Overwrite'
            )
            print(f"✅ SUCCESSFULLY PUBLISHED: {new_datasource.name}")

    except ServerResponseError as e:
        print(f"❌ Tableau Server Error: {e}")
    except Exception as e:
        print(f"❌ General Error: {e}")