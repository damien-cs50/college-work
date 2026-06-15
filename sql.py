# create all tables
CREATE TABLE [Customers] (
    [CustID] int identity(100,1),
    [CFname] varchar(50),
    [CLname] varchar(50),
    [CPhoneNo] varchar(20),
    [CEmail] varchar(100),
    [ConcessionID] int identity(400,4),
    PRIMARY KEY ([CustID])
    CONSTRAINT [FK_Customers_ConcessionID]
        FOREIGN KEY ([ConcessionID])
            REFERENCES [Concessions] ([ConcessionID])
);

CREATE TABLE [Showings] (
    [ShowID] int identity(300,3),
    [CustID] int identity(100,1),
    [BookingID] int identity(500,5),
    PRIMARY KEY ([ShowID])
    CONSTRAINT [FK_Showings_CustID]
        FOREIGN KEY ([CustID])
            REFERENCES [Customers] ([CustID] ON DELETE CASCADE)
    CONSTRAINT [FK_Showings_BookingID]
        FOREIGN KEY ([BookingID])
            REFERENCES [Bookings] ([BookingID])
);

CREATE TABLE [Films] (
    [FilmID] int identity(200,2),
    [FilmTitle] varchar(max),
    [DurationMin] int,
    [Rating] varchar(3),
    [Genre] varchar(30),
    [ShowID] int identity(300,3),
    PRIMARY KEY ([FilmID])
    CONSTRAINT [FK_Films_ShowID]
        FOREIGN KEY ([ShowID])
            REFERENCES [Showings] ([ShowID])
);

CREATE TABLE [Screens] (
    [ScreenID] varchar(8),
    [ScrType] varchar(6),
    [Capacity] int,
    [ShowID] int identity(300,3),
    [FilmID] int identity(200,2),
    PRIMARY KEY ([ScreenID])
    CONSTRAINT [FK_Screens_ShowID]
        FOREIGN KEY ([ShowID])
            REFERENCES [Showings] ([ShowID])
    CONSTRAINT [FK_Screens_FilmID]
        FOREIGN KEY ([FilmID])
            REFERENCES [Films] ([FilmID])
);

CREATE TABLE [Bookings] (
    [BookingID] int identity(500,5),
    [OnlineInPerson] char(9),
    [Date] datetime,
    PRIMARYKEY ([BookingID])
);

CREATE TABLE [Concessions] (
    [ConcessionID] int identity(400,4),
    [CustID] int identity(100,1),
    PRIMARY KEY ([ConcessionID])
    CONSTRAINT [FK_Concessions_CustID]
        FOREIGN KEY ([CustID])
            REFERENCES [Customers] ([CustID] ON DELETE CASCADE)
);

# populate tables with 5 records using INSERT INTO SQL statements
INSERT into Customers (CustID,CFname,CLname,CPhoneNo,CEmail)
values ('1','Anton','Johnson','+12452859','antonj@gmail.com'),
('2','James','Fishback','+13852395','jamesf@gmail.com'),
('3','Oscar','Issacson','+16345783','oscari@gmail.com'),
('4','Miguel','Anderson','+14567890','miguela@gmail.com'),
('5','Andrew','Black','+15732474','andrewb@gmail.com')
select * from Customers

INSERT into Showings (ShowID)
values ('10'),
('20'),
('30'),
('40'),
('50')
select * from Showings

INSERT into Films (FilmID,FilmTitle,DurationMin,Rating,Genre)
values ('25','Troy','120','9.0','Historical'),
('35','Jarhead','145','8.7','Drama'),
('45','Stripes','110','7.0','Comedy'),
('55','FMJ','180','9.0','Drama'),
('65','Casino','200','9.0','Mob')
select * from Films

INSERT into Screens (ScreenID,ScrType,Capacity)
values ('100','Normal','300'),
('200','Normal','300'),
('300','3D','200'),
('400','IMAX','250'),
('500','IMAX','250')
select * from Screens

INSERT into Bookings (BookingID,OnlineInPerson,Date)
values ('11','Online','1/1/2005'),
('22','Online','1/2/2005'),
('33','Online','1/3/2005'),
('44','InPerson','1/4/2005'),
('55','InPerson','1/5/2005')
select * from Bookings

INSERT into Concessions (ConcessionID)
values ('1000'),
('2000'),
('3000'),
('4000'),
('5000')
select * from Concessions

# create stored procedures
CREATE PROC InsertCustomer
@CustID int identity(100,1),
@CFname varchar(50),
@CLname varchar(50),
@CPhoneNo varchar(20),
@CEmail varchar(100)
As
        BEGIN TRAN
            begin try
                insert into Customer(CustID,CFname,CLname,CPhoneNo,CEmail)
                values (@CustID,@CFname,@CLname,@CPhoneNo,@CEmail)
            end try

            begin catch
                SELECT ERROR_NUMBER() AS ErrorNumber,
        ERROR_SEVERITY() AS ErrorSeverity,
        ERROR_STATE() AS ErrorState,
        ERROR_PROCEDURE() AS ErrorProcedure,
        ERROR_LINE() AS ErrorLine,
        ERROR_MESSAGE() AS ErrorMessage;

            IF @@TRANCOUNT > 0
                ROLLBACK TRANSACTION

            end catch

        IF @@TRANCOUNT > 0
    COMMIT TRANSACTION;
go
exec InsertCustomer '6','Damien','Mesen','+12763673','damienm@gmail.com'

CREATE PROC DeleteCustomer
@CustID int identity(100,1)
AS
        BEGIN TRAN
                begin try
                    Delete from Customers
                    WHERE CustID = @CustID
                end try

                begin catch
                    SELECT ERROR_PROCEDURE() AS ErrorProc,
                        ERROR_LINE() AS ErrorLine#,
                        ERROR_MESSAGE() AS ErrorMessage;

                IF @@TRANCOUNT > 0
                ROLLBACK TRANSACTION

            end catch

        IF @@TRANCOUNT > 0
    COMMIT TRANSACTION;
go
exec DeleteCustomer 5

CREATE PROC SearchBooking
@Date1 datetime
@Date2 datetime
AS
        SELECT BookingID AS Booking,
            Date AS BookingDate
        FROM Bookings
        WHERE BookingDate BETWEEN @Date1 AND @Date2
go
exec SearchBooking '1/1/2005','1/3/2005'

CREATE PROC CustomerSearch
@CEmail varchar(100)
AS
        SELECT CustID AS CustomerNumber,
            concat(CFname,' ',CLname) AS CustomerName,
            CPhoneNo AS CustomerPhoneNumber,
            CEmail AS CustomerEmail
        FROM Customers
        WHERE CEmail like '%' + @CEmail + '%'
go
exec CustomerSearch '@em'

# create 1 view
CREATE VIEW BestFilms
AS
        SELECT TOP 50
            s.ScreenID AS Screen,
            f.FilmTitle AS FilmName,
            f.Rating AS FilmRating
        FROM Screen s
        INNER JOIN Films f
        ON s.ScreenID = f.ScreenID
        WHERE f.Rating = '9.0'
        ORDER BY Genre
go

