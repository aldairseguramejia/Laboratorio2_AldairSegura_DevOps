pipeline { 
    agent any 

    stages { 
        stage('Validar Python') { 
            steps { 
                bat 'python --version' 
            } 
        } 

        stage('Instalar dependencias') { 
            steps { 
                echo 'Validando librerias nativas de procesamiento...'
            } 
        } 

        stage('Ejecutar procesamiento') { 
            steps { 
                bat 'python scripts/procesamiento.py' 
            } 
        } 

        stage('Validación final') { 
            steps { 
                echo 'Pipeline ejecutado correctamente' 
            } 
        } 
    } 
}