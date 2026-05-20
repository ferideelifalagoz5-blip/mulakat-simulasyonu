<?php 

$mysqli = new mysqli("localhost","root","test");

    if($mysqli-> connect_errno){
        echo "fail". $mysqli-> connect_errono;
    }else{
        echo "succes";

    }
    $mysqli->close();

?>