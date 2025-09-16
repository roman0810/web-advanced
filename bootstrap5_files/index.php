
<!DOCTYPE html>
<html lang="en">
<head>
	<meta http-equiv="Cache-Control" content="no-store" />

	<meta charset="UTF-8">
	<meta http-equiv="X-UA-Compatible" content="IE=edge">
	<meta name="viewport" content="width=device-width, initial-scale=1.0">
	<link rel="shortcut icon" href="img/favicon.ico" type="image/x-icon">
	<link rel="stylesheet" href="css/bootstrap.min.css">
	<link rel="stylesheet" href="css/fontello.css">
	<link rel="stylesheet" href="css/style.css">
	<?php
	include 'php/text.php';
	?>

	<title>Bootstrap</title>
</head>

<body>
	<nav class="navbar navbar-expand-lg navbar-light" style="background-color: #dcdcdc;">
	  <div class="container-fluid">
	  	<img src="img/favicon.ico" alt="LOGO" class="img-fluid" >
	    <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNav" aria-controls="navbarNav" aria-expanded="false" aria-label="Toggle navigation">
	      <span class="navbar-toggler-icon"></span>
	    </button>
	    <div class="collapse navbar-collapse" id="navbarNav">
	      <ul class="navbar-nav">
	        <li class="nav-item">
	          <a class="nav-link active" aria-current="page" href="#steps">Трененги</a>
	        </li>
	        <li class="nav-item">
	          <a class="nav-link" href="#footer">Контакты</a>
	        </li>
	      </ul>
	    </div>
	  </div>
	</nav>

	<header>
		<div class="container">
			<div class="row">
				<div class="col-xl-4 col-md-3 col-sm-12 text-center">
					<img src="img/author.png" alt="Roman" class="img-fluid my_img" >
				</div>
				<div class="col-xl-8 col-md-9 col-sm-12">
					<h1 class="text-center text-white"><?php echo $title;?></h1>
					<h5 class="text-left"><?php echo $master;?></h5>
				</div>
			</div>
		</div>
	</header>

	<section class="about">
		<div class="container">
			<div class="row">
				<div class="col-12">
					<h2 class="text-center text-uppercase color1 mb-5">О тренинге</h2>
				</div>
			</div>
			<div class="row">
				<h5 class="text-left"><?php echo $master;?></h5>

				<form action="process.php" method="POST">
				    <label for="index">index:</label>
				    <input type="text" id="index" name="F_index">
				    <button type="submit">Отправить</button>
				</form>
			</div>

		</div>
		
	</section>
	<section class="forwhom">
		<div class="container">
			<div class="row">
				<div class="col-12">
					<h2 class="text-center text-uppercase color2 mb-5">Для кого тренинг</h2>
				</div>
			</div>
			<div class="row mb-5">
				<div class="col-md-6 col-sm-12">
					<h5 class="text-center"><?php echo $pers_type1;?></h5>
				</div>
				<div class="col-md-6 col-sm-12">
					<h5 class="text-center"><?php echo $pers_type2;?></h5>
				</div>
				<div class="col-md-6 col-sm-12">
					<h5 class="text-center"><?php echo $pers_type3;?></h5>
				</div>
				<div class="col-md-6 col-sm-12">
					<h5 class="text-center"><?php echo $pers_type4;?></h5>
				</div>
			</div>
		</div>
	</section>
	<section class="author">
		<div class="container">
			<div class="row">
				<h2 class="text-center text-uppercase color1 mb-5"> Позволит вам </h2>
			</div>
			<div class="row">
				<div class="col-xl-1 col-lg-1">
					
				</div>
				<div class="col-xl-11 col-lg-11">
					<h5>
						<ul>
							<li>Кейс 2-1</li>
							<li>Кейс 2-2</li>
							<li>Кейс 2-3</li>
						</ul>
					</h5>
				</div>
			</div>
		</div>
		
	</section>

	<section class="steps" id="steps">
		<div class="container">
			<div class="row">
				<h2 class="text-center text-uppercase color2 mb-5"> шаг 1 </h2>
				<h5 class="text-left"><?php echo $master;?></h5>
				<h2 class="text-center text-uppercase color2 mb-5"> шаг 2 </h2>
				<h5 class="text-left"><?php echo $master;?></h5>
				<h2 class="text-center text-uppercase color2 mb-5"> шаг 3 </h2>
				<h5 class="text-left"><?php echo $master;?></h5>
				<h2 class="text-center text-uppercase color2 mb-5"> шаг 4 </h2>
				<h5 class="text-left"><?php echo $master;?></h5>
			</div>
		</div>
		
	</section>

	<footer id="footer"> 
		<div class="container">
			<div class="row">
				<div class="col-12 text-center">
					<a href="" target="_blank" class="btn btn-outline-light"><i class="icon-paper-plane"></i></a>
					<a href="" target="_blank" class="btn btn-outline-light"><i class="icon-phone"></i></a>
					<a href="" target="_blank" class="btn btn-outline-light"><i class="icon-mail-alt"></i></a>
				</div>
			</div>
		</div>
	</footer>

<script src="js/bootstrap.bundle.min.js"></script>
</body>
</html>